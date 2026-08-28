# cx-circuit-agent

Cisco CX onboarding agent for the **Circuit A2A platform** and **Webex Teams**.

Answers questions using RAG as a Service (RAGaaS) grounding plus Circuit LLM generation, with responses streamed through A2A task updates and artifacts.

Built on the [Circuit A2A LangGraph quickstart](https://github.com/cisco-dd-enterprise-aiml-eng/circuit-a2a-langgraph-quickstart) pattern.

---

## Table of Contents

- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Setup](#setup)
- [Configuration](#configuration)
- [Running Locally](#running-locally)
- [Production Deployment](#production-deployment)
  - [Production into Circuit](#production-into-circuit)
  - [Production into Webex](#production-into-webex)
- [Example Questions](#example-questions)
- [How It Works](#how-it-works)

---

## Project Structure

```
cx-circuit-agent/
├── app/
│   ├── __main__.py           # Server entry point — AgentCard, AgentSkill, Starlette app
│   ├── cx_agent.py           # RAGaaS-grounded agent (context + LLM streaming)
│   ├── ragaas_client.py      # RAGaaS API client (search + ingest text)
│   ├── cx_agent_executor.py  # A2A AgentExecutor (bridges agent ↔ Circuit runtime)
│   ├── llm.py                # Cisco LLM gateway wrapper (AzureChatOpenAI + OAuth2)
│   ├── JwksCache.py          # JWKS public-key cache for token validation
│   ├── oauth2_middleware.py  # Starlette middleware for Circuit bearer-token auth
│   └── schema.py             # Pydantic request schema
├── webex-bot/
│   ├── index.js              # Webex bot integration using webex-node-bot-framework
│   └── package.json          # Node.js dependencies for Webex bot
├── kb/                       # Legacy local KB retained for reference/migration
├── deploy/                   # Deployment scripts and configurations
├── chainlit_app.py           # Chainlit UI for interactive chat interface
├── requirements.txt
├── .env.example
└── README.md
```

---

## Prerequisites

- Python 3.12+
- Access to the Cisco LLM Gateway (`chat-ai.cisco.com`) with valid credentials
- RAGaaS API credentials (search and ingest)
- A registered agent in the [Circuit UI](https://circuit.cisco.com) (for Circuit production)
- Webex bot token and webhook URL (for Webex production)

---

## Setup

```bash
cd cx-circuit-agent
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## Configuration

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

### Environment Variables

| Variable | Required | Description |
|---|---|---|
| **Cisco LLM Gateway** |
| `CIRCUIT_LLM_API_APP_KEY` | Yes | Cisco LLM Gateway app key |
| `CIRCUIT_LLM_API_CLIENT_ID` | Yes | OAuth2 client ID for LLM access |
| `CIRCUIT_LLM_API_CLIENT_SECRET` | Yes | OAuth2 client secret for LLM access |
| `CIRCUIT_LLM_API_ENDPOINT` | Yes | `https://chat-ai.cisco.com` |
| `CIRCUIT_LLM_API_MODEL_NAME` | No | Default: `gpt-4o` |
| `CIRCUIT_LLM_API_VERSION` | No | Default: `2025-01-01-preview` |
| **RAGaaS Configuration** |
| `RAGAAS_SEARCH_API_KEY` | Yes | RAGaaS API key for query path |
| `RAGAAS_SEARCH_CLIENT_ID` | Yes | OAuth2 client ID for RAGaaS search |
| `RAGAAS_SEARCH_CLIENT_SECRET` | Yes | OAuth2 client secret for RAGaaS search |
| `RAGAAS_INGEST_API_KEY` | For ingest scripts | API key for ingestion path |
| `RAGAAS_INGEST_CLIENT_ID` | For ingest scripts | OAuth2 client ID for ingestion |
| `RAGAAS_INGEST_CLIENT_SECRET` | For ingest scripts | OAuth2 client secret for ingestion |
| **Circuit A2A Token Validation** |
| `JWKS_URI` | Post-registration | Provided by Circuit after L1 approval |
| `AUDIENCE` | Post-registration | Expected `aud` claim in Circuit JWTs |
| `ISSUER` | Post-registration | Expected `iss` claim in Circuit JWTs |
| `CIRCUIT_CLIENT_ID` | Post-registration | Your agent's Circuit client ID |
| **Webex Bot Configuration** |
| `BOTTOKEN` | For Webex | Webex bot access token |
| `WEBHOOKURL` | For Webex | Public URL for Webex webhooks |
| `CX_AGENT_API` | For Webex | Backend API endpoint (default: `http://localhost:8501/api/chat`) |

> **Note**: Token validation is automatically enabled once `CIRCUIT_CLIENT_ID` is set.
> Leave it blank for local development — the server runs in unauthenticated mode.

---

## Running Locally

```bash
# Load env vars
source .env   # or: export $(cat .env | xargs)

# Start the agent server
python3 app --host 0.0.0.0 --port 8080
```

The agent card (required by Circuit for registration) is available at:
```
http://localhost:8080/.well-known/agent.json
```

### Running with Chainlit UI

For an interactive web interface:

```bash
chainlit run chainlit_app.py --port 8501
```

---

## Production Deployment

The CX Agent bot is currently deployed in production and supports two platforms:

### Production into Circuit

#### Current Deployment

- **Platform**: OpenShift
- **Deployment Path**: `/opt/cx-agent`
- **Protocol**: Circuit A2A (Agent-to-Agent)
- **Purpose**: Provide CX support by answering questions about Cisco CX organization, services, platforms, and personnel

#### Bot Functionality

The Circuit bot uses the A2A protocol to:
- Answer questions using RAGaaS-grounded context retrieval
- Stream responses in real-time through A2A task updates
- Maintain conversation history and context
- Provide citations and source references
- Support complex queries about:
  - CX Engineering leadership and organization
  - Cisco IQ Platform architecture
  - Service portfolio (Professional Services, Support tiers)
  - Acronyms and terminology
  - Platform capabilities (AVF, SaC, TAC AI)

#### Circuit Registration Process

1. **Prepare Your Agent**
   - Clone the Circuit A2A sample repository:
     - GitHub.com (IT): [circuit-a2a-langgraph-quickstart](https://github.com/cisco-dd-enterprise-aiml-eng/circuit-a2a-langgraph-quickstart)
     - GitHub Enterprise: [circuit-a2a-langgraph-quickstart](https://wwwin-github.cisco.com/esearch/circuit-a2a-langgraph-quickstart)
     - Or download as ZIP: [circuit-a2a-langgraph-quickstart-master.zip](https://cisco.sharepoint.com/:u:/r/sites/CIRCUIT/Shared%20Documents/Agents/circuit-a2a-langgraph-quickstart-master.zip?csf=1&web=1&e=YL9vsw)
   
   - Ensure your agent implements:
     - A2A streaming responses
     - Conversation memory
     - Agent card at `/.well-known/agent.json`

2. **Host Your Agent**
   - Deploy to a publicly reachable URL (production uses OpenShift)
   - Ensure the A2A endpoint is accessible
   - Configure HTTPS (required for production)

3. **Expose the Agent Card**
   - The agent card must be available at `https://<your-host>/.well-known/agent.json`
   - This card describes your agent's capabilities and endpoints

4. **Register in Circuit UI**
   - Navigate to [Circuit UI](https://circuit.cisco.com)
   - Click "Register Agent"
   - Enter your agent card URL: `https://<your-host>/.well-known/agent.json`
   - Submit for L1 approval

5. **Implement JWT Token Validation**
   - After L1 approval, Circuit provides:
     - `JWKS_URI` - JWKS endpoint for public key retrieval
     - `AUDIENCE` - Expected `aud` claim in JWTs
     - `ISSUER` - Expected `iss` claim in JWTs
     - `CIRCUIT_CLIENT_ID` - Your agent's client ID
   
   - Add these to your `.env` file
   - Restart the server to enable token validation
   - The OAuth2 middleware will now validate all incoming requests

6. **Test Your Agent**
   - Access your agent through Circuit UI
   - Verify streaming responses work correctly
   - Test conversation memory across multiple queries
   - Validate source citations are displayed

#### Circuit A2A Protocol Details

The A2A protocol enables:
- **Bidirectional Communication**: Agents can invoke other agents
- **Streaming Responses**: Real-time token streaming through task updates
- **Task Management**: Status updates, progress tracking, and artifacts
- **OAuth2 Security**: JWT token validation with JWKS
- **Agent Discovery**: Agent card for capability advertisement

#### Troubleshooting Circuit Deployment

- **Agent card not accessible**: Verify HTTPS is configured and firewall rules allow access
- **Token validation failing**: Check `JWKS_URI`, `AUDIENCE`, `ISSUER` values match Circuit-provided credentials
- **Streaming not working**: Ensure A2A task updates are properly formatted
- **No responses**: Check LLM gateway credentials and RAGaaS connectivity

#### Circuit Developer Resources

- **Circuit UI**: [https://circuit.cisco.com](https://circuit.cisco.com)
- **Circuit Agent Developer Guide**: Available on [Circuit SharePoint](https://cisco.sharepoint.com/sites/CIRCUIT)
- **A2A SDK Samples**: [https://github.com/a2aproject/a2a-samples](https://github.com/a2aproject/a2a-samples)
- **Support**: Contact the Circuit team via Webex space or ServiceNow

---

### Production into Webex

#### Current Deployment

- **Platform**: OpenShift
- **Deployment Path**: `/opt/cx-agent` (shared with Circuit)
- **Protocol**: Webex Bot Framework with webhook integration
- **Bot Framework**: webex-node-bot-framework (Node.js)
- **Purpose**: Provide CX support through Webex Teams messaging interface

#### Bot Functionality

The Webex bot (`webex-bot/index.js`):
- Integrates with the CX Agent backend API
- Supports streaming SSE responses from the agent
- Maintains session-based conversation history
- Provides help and clear commands
- Handles bot name stripping for cleaner queries
- Includes health check endpoints

#### Webex Bot Setup

1. **Prerequisites**
   - Node.js 16+ installed
   - Webex bot access token (create at [Webex Developer Portal](https://developer.webex.com))
   - Public webhook URL (requires HTTPS)

2. **Install Dependencies**
   ```bash
   cd webex-bot
   npm install
   ```

3. **Configure Environment**
   Create `.env` file in `webex-bot/` directory:
   ```env
   BOTTOKEN=your-webex-bot-token-here
   WEBHOOKURL=https://your-public-domain.com/webhook
   CX_AGENT_API=http://localhost:8501/api/chat
   PORT=7001
   ```

4. **Start the Webex Bot**
   ```bash
   # Development
   npm run dev
   
   # Production
   npm start
   ```

#### Webex Bot Features

- **Commands**:
  - `help` - Display available commands and usage instructions
  - `clear` / `reset` / `new` - Clear conversation history and start fresh
  - Direct questions - Bot forwards to CX Agent and streams responses

- **Session Management**:
  - Unique session ID per user/room combination
  - Conversation context preserved across messages
  - Clear history to start new conversations

- **Response Handling**:
  - Parses SSE (Server-Sent Events) streaming responses
  - Assembles complete responses from chunks
  - Displays source citations when available
  - Error handling with user-friendly messages

#### Webex Webhook Configuration

The bot exposes webhook endpoints:
- `POST /` - Main webhook endpoint
- `POST /webhook` - Alternative webhook endpoint
- `GET /` - Status check (returns "CX Knowledge Base Bot is running!")
- `GET /health` - Health check with uptime information

#### Deploying Webex Bot to Production

1. **OpenShift Deployment** (Current Production Setup)
   - Application deployed at `/opt/cx-agent`
   - Backend API runs on port 8501
   - Webex bot runs on port 7001
   - Both services share environment configuration

2. **Environment Variables for Production**
   ```bash
   # Backend CX Agent API
   CIRCUIT_LLM_API_APP_KEY=<your-key>
   CIRCUIT_LLM_API_CLIENT_ID=<your-client-id>
   CIRCUIT_LLM_API_CLIENT_SECRET=<your-secret>
   CIRCUIT_LLM_API_ENDPOINT=https://chat-ai.cisco.com
   RAGAAS_SEARCH_API_KEY=<your-key>
   RAGAAS_SEARCH_CLIENT_ID=<your-client-id>
   RAGAAS_SEARCH_CLIENT_SECRET=<your-secret>
   
   # Webex Bot
   BOTTOKEN=<your-webex-bot-token>
   WEBHOOKURL=<your-public-webhook-url>
   CX_AGENT_API=http://localhost:8501/api/chat
   PORT=7001
   ```

3. **Start Services in Production**
   ```bash
   # Start backend API (Chainlit)
   chainlit run chainlit_app.py --port 8501 --host 0.0.0.0 &
   
   # Start Webex bot
   cd webex-bot && npm start &
   ```

4. **Configure Webex Webhook**
   - Log into [Webex Developer Portal](https://developer.webex.com)
   - Navigate to your bot
   - Add webhook with your public URL
   - Set target URL to `https://<your-domain>/webhook`
   - Select resource `messages` and event `created`

#### Testing the Webex Bot

1. **Add Bot to Webex Space**
   - Search for your bot name in Webex
   - Add to a space or start 1:1 chat

2. **Test Commands**
   ```
   @YourBot help
   @YourBot Who leads CX Engineering?
   @YourBot What is the Cisco IQ platform?
   @YourBot clear
   ```

3. **Verify Functionality**
   - Bot responds to mentions
   - Streaming responses appear in real-time
   - Source citations are included
   - Conversation history is maintained
   - Clear command resets the session

#### Webex Bot Architecture

```
User (Webex) 
    ↓
Webex Cloud 
    ↓ (webhook)
Webex Bot (Node.js, port 7001)
    ↓ (HTTP POST with SSE)
CX Agent API (Chainlit, port 8501)
    ↓
RAGaaS + Circuit LLM
    ↓
Response (streamed back through chain)
```

#### Troubleshooting Webex Deployment

- **Bot not responding**: 
  - Check webhook URL is publicly accessible
  - Verify BOTTOKEN is valid
  - Check bot server logs for errors

- **API connection failing**:
  - Ensure CX_AGENT_API points to correct backend
  - Verify backend is running on port 8501
  - Check firewall rules for internal communication

- **Streaming not working**:
  - Verify SSE parsing in `queryAgent` function
  - Check backend API returns proper SSE format
  - Review error logs for parsing issues

- **Session management issues**:
  - Sessions stored in memory (lost on restart)
  - Use `/clear` command to reset problematic sessions
  - Check sessionMap for debugging

#### Webex vs Circuit Comparison

| Feature | Webex Bot | Circuit Bot |
|---------|-----------|-------------|
| **Protocol** | Webhook + REST API | Circuit A2A |
| **Streaming** | SSE (Server-Sent Events) | A2A Task Updates |
| **Auth** | Bot Token | OAuth2 JWT |
| **Session** | In-memory Map | A2A Task Context |
| **Deployment** | Node.js + Python Backend | Python Only |
| **User Interface** | Webex Teams | Circuit UI |

---

## Example Questions

```
Who leads CX Engineering?
What is the difference between Cisco Professional Services Subscription and Transactional?
What does AVF stand for and what does it do?
Give me an overview of the Cisco IQ platform
Who is Liz Centoni and what does she own?
What services replaced BCS (Business Critical Services)?
What changed in the December 14 2025 portfolio rebrand?
What is the GA date for IQ Virtual Appliance?
Tell me about the CX Connector
What is RAGaaS and how is it used?
```

---

## How It Works

### Circuit A2A Flow

On each question:
1. The executor receives the A2A request and extracts query text
2. The agent queries RAGaaS chat API for grounded context/answer material
3. Circuit LLM is prompted with the user question plus RAGaaS context
4. Tokens are streamed back over A2A status updates
5. The full response is written to the final A2A artifact

### Webex Bot Flow

On each message:
1. Webex sends webhook notification to bot endpoint
2. Bot extracts message text and retrieves/creates session ID
3. Bot sends POST request to CX Agent API with query and session ID
4. CX Agent API streams SSE response chunks
5. Bot parses SSE, assembles complete response
6. Bot sends formatted response back to Webex space

### RAGaaS Integration

Both platforms use RAGaaS for knowledge retrieval:
- **Query Path**: Searches indexed CX knowledge base
- **Context Retrieval**: Returns relevant document chunks
- **Citation Tracking**: Provides source references
- **OAuth2 Auth**: Secure API access with client credentials
- **Timeout Handling**: 30-second default timeout

---

## Production Maintenance

### Monitoring

- Check application logs in OpenShift
- Monitor API response times
- Track RAGaaS query success rates
- Review LLM gateway usage and costs

### Updates

- Pull latest changes: `git pull origin main`
- Update dependencies: `pip install -r requirements.txt --upgrade`
- For Webex bot: `cd webex-bot && npm update`
- Restart services after updates

### Backup and Recovery

- Environment variables stored in OpenShift secrets
- Conversation data stored in SQLite: `/opt/cx-agent/.chainlit/data.db`
- Knowledge base in `kb/` directory
- Configuration files in `.env`

---

## Security Considerations

### Circuit Production
- JWT token validation enabled with JWKS
- OAuth2 client credentials for LLM and RAGaaS access
- HTTPS required for all endpoints
- Circuit L1 approval required for registration

### Webex Production
- Bot token authentication
- Webhook URL validation
- Internal API endpoints not exposed publicly
- Secure credential management

### Best Practices
- Rotate credentials regularly
- Use OpenShift secrets for sensitive data
- Enable audit logging
- Monitor for unusual activity
- Keep dependencies updated

---

## Support and Resources

- **Circuit Documentation**: [Circuit SharePoint](https://cisco.sharepoint.com/sites/CIRCUIT)
- **Webex Developer Portal**: [https://developer.webex.com](https://developer.webex.com)
- **RAGaaS Documentation**: Available through Cisco LLM Gateway portal
- **Repository**: [https://github.com/shubhangtyagi123/cx-agent](https://github.com/shubhangtyagi123/cx-agent)
- **Issues**: Contact the CX Engineering team or create GitHub issue

---

## License

Cisco Internal Use Only - Confidential

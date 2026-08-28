# CX Knowledge Base Agent Design

## Overview

The CX Knowledge Base Agent is an A2A-compatible service that accepts user questions and streams responses from the Cisco LLM gateway.

The runtime is intentionally simple:

1. Receive a user request over A2A.
2. Extract query text in the executor.
3. Send prompt + system guidance to the LLM.
4. Stream partial tokens as A2A task status updates.
5. Persist the final answer as the task artifact.

## Key Components

- app/__main__.py
- app/cx_agent_executor.py
- app/cx_agent.py
- app/llm.py
- app/oauth2_middleware.py
- app/JwksCache.py

## Runtime Flow

1. `CXAgentExecutor.execute` reads the query from the incoming request.
2. `CXAgent.stream` calls the configured Circuit LLM and yields streaming chunks.
3. `TaskUpdater` forwards chunk updates to the caller.
4. On completion, the executor emits a final artifact with the full answer.

## Security

- OAuth2/JWT validation is handled by middleware when registration settings are present:
  - `JWKS_URI`
  - `AUDIENCE`
  - `ISSUER`
  - `CIRCUIT_CLIENT_ID`
- If `CIRCUIT_CLIENT_ID` is unset, the service can run in local development mode without token validation.

## Operational Notes

- The app serves the agent card at `/.well-known/agent.json`.
- The app serves this design doc at `/docs`.
- Health checks can target the agent card endpoint.

## Environment Variables

Required:

- `CIRCUIT_LLM_API_APP_KEY`
- `CIRCUIT_LLM_API_CLIENT_ID`
- `CIRCUIT_LLM_API_CLIENT_SECRET`
- `CIRCUIT_LLM_API_ENDPOINT`

Optional:

- `CIRCUIT_LLM_API_MODEL_NAME`
- `CIRCUIT_LLM_API_VERSION`
- `AGENT_PUBLIC_URL`
- `JWKS_URI`
- `AUDIENCE`
- `ISSUER`
- `CIRCUIT_CLIENT_ID`

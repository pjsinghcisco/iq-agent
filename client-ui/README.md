# CX Knowledge Base Chat UI

A modern React-based chat interface for the Cisco CX Knowledge Base Agent.

## Features

- Clean, modern chat interface
- Real-time streaming responses from the agent
- Session persistence within the browser
- Example questions to get started
- Responsive design
- No build step required - runs directly in the browser

## Quick Start

### 1. Start the Agent Server

First, make sure the agent server is running:

```bash
cd /Users/shubtyag/cx-circuit-agent
source .env  # or: export $(cat .env | xargs)
python3 app --host 0.0.0.0 --port 8080
```

The server must be running at `http://localhost:8080` for the UI to connect.

### 2. Start the UI Server

In a new terminal:

```bash
cd /Users/shubtyag/cx-circuit-agent/client-ui
python3 serve.py
```

### 3. Open in Browser

Navigate to: http://localhost:3000

## How It Works

The chat UI communicates with the agent server using the Circuit A2A protocol:
- Sends questions via JSON-RPC over Server-Sent Events (SSE)
- Receives streaming responses in real-time
- Maintains conversation context using a session ID

## Architecture

```
┌─────────────────┐         JSON-RPC/SSE         ┌──────────────────┐
│   Browser UI    │ ◄────────────────────────► │  Agent Server    │
│  (React App)    │      http://localhost:8080  │  (Starlette)     │
│  port 3000      │                              │  port 8080       │
└─────────────────┘                              └──────────────────┘
                                                           │
                                                           ▼
                                                  ┌──────────────────┐
                                                  │  LangGraph Agent │
                                                  │  + KB Tools      │
                                                  └──────────────────┘
```

## Files

- `index.html` - Complete React chat application (uses React via CDN)
- `serve.py` - Simple Python HTTP server to serve the UI
- `README.md` - This file

## Customization

### Changing the Agent URL

Edit the `AGENT_URL` constant in `index.html`:

```javascript
const AGENT_URL = 'http://localhost:8080';
```

### Styling

All styles are contained in the `<style>` section of `index.html`. The design uses:
- CSS Grid and Flexbox for layout
- CSS animations for smooth transitions
- Gradient backgrounds
- Custom scrollbars

### Example Questions

Modify the `exampleQuestions` array in `index.html`:

```javascript
const exampleQuestions = [
    "Who leads CX Engineering?",
    "What does AVF stand for?",
    // Add your own examples here
];
```

## Troubleshooting

### "Failed to connect" error

Make sure:
1. The agent server is running at `http://localhost:8080`
2. CORS is enabled on the server (already configured)
3. Your `.env` file has all required credentials

### No response from agent

Check the browser console (F12) for errors. The agent server logs will also show any issues.

### Port 3000 already in use

Edit `serve.py` and change the `PORT` variable to another port (e.g., 3001).

## Production Deployment

For production use:

1. Build a proper React app with bundling (Vite, Next.js, etc.)
2. Update CORS settings to allow only your domain
3. Add authentication if needed
4. Deploy the UI to a CDN or static hosting
5. Deploy the agent server to Vercel or another platform

## Browser Compatibility

Requires a modern browser with support for:
- ES6+ JavaScript
- Fetch API
- ReadableStream
- CSS Grid and Flexbox

Tested on: Chrome, Firefox, Safari, Edge (latest versions)

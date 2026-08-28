"""
FastAPI Web Server for Cisco CX Knowledge Base Chat UI
Serves the static HTML and provides chat API endpoints.
Each session gets its own CX Agent instance.
"""

import os
import sys
from typing import Optional, Dict
from weakref import WeakValueDictionary
import threading
import time

# Add app directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "app"))

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import json
import asyncio

# Load environment variables
load_dotenv()

from cx_agent import CXAgent

app = FastAPI(title="Cisco CX Knowledge Base")

# Store agents per session - each chat gets its own agent
agents: Dict[str, CXAgent] = {}
agents_lock = threading.Lock()

# Cleanup old agents periodically (agents older than 1 hour)
AGENT_TTL = 3600  # 1 hour
agent_last_used: Dict[str, float] = {}


def get_or_create_agent(session_id: str) -> CXAgent:
    """Get existing agent for session or create a new one."""
    with agents_lock:
        now = time.time()
        
        # Cleanup old agents
        expired = [sid for sid, last_used in agent_last_used.items() 
                   if now - last_used > AGENT_TTL]
        for sid in expired:
            if sid in agents:
                del agents[sid]
            if sid in agent_last_used:
                del agent_last_used[sid]
        
        # Get or create agent
        if session_id not in agents:
            agents[session_id] = CXAgent()
        
        agent_last_used[session_id] = now
        return agents[session_id]


def clear_agent(session_id: str):
    """Clear agent for a session."""
    with agents_lock:
        if session_id in agents:
            del agents[session_id]
        if session_id in agent_last_used:
            del agent_last_used[session_id]


# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = "default"


@app.get("/", response_class=HTMLResponse)
async def serve_ui():
    """Serve the main chat UI."""
    html_path = os.path.join(os.path.dirname(__file__), "static", "index.html")
    with open(html_path, "r") as f:
        return HTMLResponse(content=f.read())


@app.post("/api/chat")
async def chat(request: ChatRequest):
    """Handle chat messages with streaming response."""
    query = request.message.strip()
    session_id = request.session_id or "default"
    
    if not query:
        return JSONResponse({"error": "Empty message"}, status_code=400)
    
    # Check for special commands
    if query.lower() in ["/clear", "/reset", "/new"]:
        clear_agent(session_id)
        return JSONResponse({"response": "Conversation history cleared."})
    
    if query.lower() in ["/help", "/?", "/h"]:
        return JSONResponse({
            "response": "**Commands:**\n- /clear - Clear conversation history\n- /help - Show this help\n\n**Tips:**\n- Ask follow-up questions - I remember our conversation\n- Click source links to view KB documents"
        })
    
    # Get or create agent for this session
    agent = get_or_create_agent(session_id)
    
    async def generate():
        """Stream the response."""
        try:
            full_response = ""
            async for chunk in agent.stream(query, session_id):
                content = chunk.get("content", "")
                if content:
                    full_response += content
                    yield f"data: {json.dumps({'content': content})}\n\n"
                
                if chunk.get("is_task_complete"):
                    break
            
            yield f"data: {json.dumps({'done': True})}\n\n"
            
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"
    
    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        }
    )


@app.post("/api/chat/sync")
async def chat_sync(request: ChatRequest):
    """Handle chat messages with non-streaming response."""
    query = request.message.strip()
    session_id = request.session_id or "default"
    
    if not query:
        return JSONResponse({"error": "Empty message"}, status_code=400)
    
    # Check for special commands
    if query.lower() in ["/clear", "/reset", "/new"]:
        clear_agent(session_id)
        return JSONResponse({"response": "Conversation history cleared."})
    
    # Get or create agent for this session
    agent = get_or_create_agent(session_id)
    
    try:
        full_response = ""
        async for chunk in agent.stream(query, session_id):
            content = chunk.get("content", "")
            if content:
                full_response += content
            
            if chunk.get("is_task_complete"):
                break
        
        return JSONResponse({"response": full_response})
        
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)


@app.delete("/api/session/{session_id}")
async def delete_session(session_id: str):
    """Delete a session and its agent."""
    clear_agent(session_id)
    return JSONResponse({"status": "ok"})


@app.get("/health")
async def health():
    """Health check endpoint."""
    with agents_lock:
        return {"status": "healthy", "active_sessions": len(agents)}


@app.get("/kb-docs", response_class=HTMLResponse)
async def docs_viewer(file: Optional[str] = None):
    """Serve KB documents with a styled viewer."""
    kb_source_dir = os.path.join(os.path.dirname(__file__), "kb", "source")
    
    # Get list of all KB files
    kb_files = []
    if os.path.exists(kb_source_dir):
        kb_files = sorted([f for f in os.listdir(kb_source_dir) if f.endswith(".md")])
    
    # Build file list HTML
    file_list_html = ""
    for f in kb_files:
        display_name = f[:-3].replace("-", " ").replace("_", " ").title()
        active_class = "active" if f == file else ""
        file_list_html += f'<a href="/docs?file={f}" class="file-item {active_class}">{display_name}</a>\n'
    
    # Get content if file is specified
    content_html = ""
    title = "Knowledge Base Documents"
    if file:
        # Sanitize filename to prevent directory traversal
        safe_file = os.path.basename(file)
        file_path = os.path.join(kb_source_dir, safe_file)
        
        if os.path.exists(file_path) and safe_file.endswith(".md"):
            with open(file_path, "r") as f:
                content = f.read()
            title = safe_file[:-3].replace("-", " ").replace("_", " ").title()
            # Simple markdown to HTML conversion for display
            content_html = f'<pre class="markdown-content">{content}</pre>'
        else:
            content_html = '<p class="error">File not found.</p>'
    else:
        content_html = '''
        <div class="welcome">
            <h2>Welcome to the CX Knowledge Base</h2>
            <p>Select a document from the sidebar to view its contents.</p>
        </div>
        '''
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - CX Knowledge Base</title>
    <style>
        :root {{
            --bg-sidebar: #171717;
            --bg-main: #212121;
            --bg-hover: #2f2f2f;
            --bg-active: #343434;
            --text-primary: #ececec;
            --text-secondary: #8e8e8e;
            --border: #444444;
            --accent-blue: #02c8ff;
        }}
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        html, body {{
            height: 100%;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: var(--bg-main);
            color: var(--text-primary);
        }}
        .app {{ display: flex; height: 100vh; }}
        .sidebar {{
            width: 280px;
            background: var(--bg-sidebar);
            border-right: 1px solid var(--border);
            display: flex;
            flex-direction: column;
            flex-shrink: 0;
        }}
        .sidebar-header {{
            padding: 16px;
            border-bottom: 1px solid var(--border);
        }}
        .sidebar-header h1 {{
            font-size: 16px;
            font-weight: 600;
        }}
        .sidebar-header .cisco-accent {{ color: var(--accent-blue); }}
        .back-link {{
            display: inline-block;
            margin-top: 8px;
            color: var(--accent-blue);
            text-decoration: none;
            font-size: 14px;
        }}
        .back-link:hover {{ text-decoration: underline; }}
        .file-list {{
            flex: 1;
            overflow-y: auto;
            padding: 8px;
        }}
        .file-item {{
            display: block;
            padding: 10px 12px;
            border-radius: 8px;
            color: var(--text-primary);
            text-decoration: none;
            font-size: 14px;
            margin-bottom: 2px;
            transition: background 0.2s;
        }}
        .file-item:hover {{ background: var(--bg-hover); }}
        .file-item.active {{ background: var(--bg-active); }}
        .main-content {{
            flex: 1;
            overflow-y: auto;
            padding: 24px;
        }}
        .main-content h1 {{
            font-size: 24px;
            margin-bottom: 16px;
            color: var(--accent-blue);
        }}
        .markdown-content {{
            background: var(--bg-sidebar);
            padding: 20px;
            border-radius: 8px;
            white-space: pre-wrap;
            word-wrap: break-word;
            font-family: 'SF Mono', Monaco, 'Cascadia Code', monospace;
            font-size: 14px;
            line-height: 1.6;
            overflow-x: auto;
        }}
        .welcome {{
            text-align: center;
            padding: 60px 20px;
            color: var(--text-secondary);
        }}
        .welcome h2 {{ color: var(--text-primary); margin-bottom: 12px; }}
        .error {{ color: #ef4444; padding: 20px; }}
        @media (max-width: 768px) {{
            .sidebar {{ width: 200px; }}
        }}
    </style>
</head>
<body>
    <div class="app">
        <aside class="sidebar">
            <div class="sidebar-header">
                <h1><span class="cisco-accent">CX</span> Knowledge Base</h1>
                <a href="/" class="back-link">← Back to Chat</a>
            </div>
            <nav class="file-list">
                {file_list_html}
            </nav>
        </aside>
        <main class="main-content">
            <h1>{title}</h1>
            {content_html}
        </main>
    </div>
</body>
</html>'''
    
    return HTMLResponse(content=html)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8501)

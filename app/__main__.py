"""
__main__.py — Circuit A2A server entry point for the CX Knowledge Base Agent

Usage:
    python3 app --host 0.0.0.0 --port 8080

Environment variables required:
    CIRCUIT_LLM_API_APP_KEY         Cisco LLM gateway app key
    CIRCUIT_LLM_API_CLIENT_ID       OAuth2 client ID for LLM access
    CIRCUIT_LLM_API_CLIENT_SECRET   OAuth2 client secret for LLM access
    CIRCUIT_LLM_API_ENDPOINT        Cisco LLM endpoint (https://chat-ai.cisco.com)

Environment variables required after Circuit L1 approval:
    JWKS_URI            JWKS endpoint provided by Circuit after registration
    AUDIENCE            Expected 'aud' claim in Circuit-issued JWTs
    ISSUER              Expected 'iss' claim in Circuit-issued JWTs
    CIRCUIT_CLIENT_ID   Your agent's Circuit client ID (enables token validation)

Optional:
    CIRCUIT_LLM_API_MODEL_NAME   Model to use (default: gpt-4o)
    CIRCUIT_LLM_API_VERSION      API version (default: 2025-01-01-preview)
"""

from __future__ import annotations

import logging
import os
import sys

# When run as `python -m app`, Python adds the package dir to sys.path but not
# the package's own directory; add it so sibling modules (cx_agent, etc.) resolve.
sys.path.insert(0, os.path.dirname(__file__))

from pathlib import Path

import click
import httpx
import uvicorn
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import HTMLResponse, Response
from starlette.routing import Route

from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import (
    BasePushNotificationSender,
    InMemoryPushNotificationConfigStore,
    InMemoryTaskStore,
)
from a2a.types import (
    AgentCapabilities,
    AgentCard,
    AgentSkill,
)

from cx_agent import CXAgent
from cx_agent_executor import CXAgentExecutor
from oauth2_middleware import OAuth2Middleware

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s — %(message)s")
log = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Required env-var validation
# ---------------------------------------------------------------------------

_REQUIRED_ENV = [
    "CIRCUIT_LLM_API_APP_KEY",
    "CIRCUIT_LLM_API_CLIENT_ID",
    "CIRCUIT_LLM_API_CLIENT_SECRET",
    "CIRCUIT_LLM_API_ENDPOINT",
    "RAGAAS_SEARCH_API_KEY",
    "RAGAAS_SEARCH_CLIENT_ID",
    "RAGAAS_SEARCH_CLIENT_SECRET",
]


def _check_env() -> None:
    missing = [k for k in _REQUIRED_ENV if not os.getenv(k)]
    if missing:
        log.error("Missing required environment variables: %s", ", ".join(missing))
        log.error("Set them in your shell or in a .env file before starting the server.")
        sys.exit(1)


# ---------------------------------------------------------------------------
# Knowledge Base directory
# ---------------------------------------------------------------------------

_KB_DIR = Path(__file__).parent.parent / "kb"
_KB_SOURCE_DIR = _KB_DIR / "source"


# ---------------------------------------------------------------------------
# Docs endpoint - serves DESIGN-DOC.md as HTML
# ---------------------------------------------------------------------------

# Find the docs directory relative to this file
_DOCS_DIR = Path(__file__).parent.parent / "docs"
_DESIGN_DOC_PATH = _DOCS_DIR / "DESIGN-DOC.md"


def _render_markdown_to_html(markdown_content: str, title: str = "Documentation", is_kb_doc: bool = False) -> str:
    """Render markdown to HTML with GitHub-style styling."""
    # Simple markdown to HTML conversion for headers, code blocks, lists, etc.
    import html
    import re
    
    content = html.escape(markdown_content)
    
    # Code blocks (```...```)
    content = re.sub(
        r'```(\w*)\n(.*?)```',
        lambda m: f'<pre><code class="language-{m.group(1)}">{m.group(2)}</code></pre>',
        content,
        flags=re.DOTALL
    )
    
    # Inline code (`...`)
    content = re.sub(r'`([^`]+)`', r'<code>\1</code>', content)
    
    # Headers
    content = re.sub(r'^### (.+)$', r'<h3>\1</h3>', content, flags=re.MULTILINE)
    content = re.sub(r'^## (.+)$', r'<h2>\1</h2>', content, flags=re.MULTILINE)
    content = re.sub(r'^# (.+)$', r'<h1>\1</h1>', content, flags=re.MULTILINE)
    
    # Bold and italic
    content = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', content)
    content = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', content)
    
    # Links
    content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', content)
    
    # Horizontal rules
    content = re.sub(r'^---+$', r'<hr>', content, flags=re.MULTILINE)
    
    # Tables (basic support)
    lines = content.split('\n')
    in_table = False
    table_lines = []
    result_lines = []
    for line in lines:
        if '|' in line and not line.strip().startswith('<'):
            if not in_table:
                in_table = True
                table_lines = []
            table_lines.append(line)
        else:
            if in_table:
                # Process table
                result_lines.append(_render_table(table_lines))
                in_table = False
                table_lines = []
            result_lines.append(line)
    
    if in_table:
        result_lines.append(_render_table(table_lines))
    
    content = '\n'.join(result_lines)
    
    # Paragraphs (double newlines)
    content = re.sub(r'\n\n+', '</p><p>', content)
    content = f'<p>{content}</p>'
    
    # List items
    content = re.sub(r'<p>- (.+?)</p>', r'<ul><li>\1</li></ul>', content)
    content = re.sub(r'</ul>\s*<ul>', '', content)  # Merge adjacent lists
    
    # Different header for KB docs vs design docs
    if is_kb_doc:
        header_html = f"""
    <div class="header">
        <h1>📚 {title}</h1>
        <p>CX Knowledge Base Document</p>
        <a href="/" class="back-link">← Back to Chat</a>
    </div>"""
    else:
        header_html = """
    <div class="header">
        <h1>CX Platform Agent</h1>
        <p>Design Documentation</p>
    </div>"""
    
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            line-height: 1.6;
            max-width: 900px;
            margin: 0 auto;
            padding: 20px;
            color: #333;
            background: #fff;
        }}
        h1, h2, h3 {{ color: #0d274d; margin-top: 1.5em; }}
        h1 {{ border-bottom: 2px solid #049fd9; padding-bottom: 0.3em; }}
        h2 {{ border-bottom: 1px solid #ddd; padding-bottom: 0.2em; }}
        code {{
            background: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'SF Mono', Consolas, monospace;
            font-size: 0.9em;
        }}
        pre {{
            background: #f6f8fa;
            padding: 16px;
            border-radius: 6px;
            overflow-x: auto;
            border: 1px solid #e1e4e8;
        }}
        pre code {{
            background: none;
            padding: 0;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 1em 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 8px 12px;
            text-align: left;
        }}
        th {{
            background: #f6f8fa;
            font-weight: 600;
        }}
        tr:nth-child(even) {{ background: #f9f9f9; }}
        a {{ color: #049fd9; }}
        hr {{ border: none; border-top: 1px solid #ddd; margin: 2em 0; }}
        ul {{ padding-left: 2em; }}
        li {{ margin: 0.3em 0; }}
        .header {{
            background: linear-gradient(135deg, #0d274d 0%, #049fd9 100%);
            color: white;
            padding: 20px;
            margin: -20px -20px 20px -20px;
            border-radius: 0 0 8px 8px;
        }}
        .header h1 {{ color: white; border: none; margin: 0; }}
        .header p {{ margin: 10px 0 0 0; opacity: 0.9; }}
        .header .back-link {{
            color: white;
            opacity: 0.8;
            text-decoration: none;
            display: inline-block;
            margin-top: 10px;
            font-size: 0.9em;
        }}
        .header .back-link:hover {{
            opacity: 1;
        }}
        .kb-meta {{
            background: #f6f8fa;
            border: 1px solid #e1e4e8;
            border-radius: 6px;
            padding: 12px 16px;
            margin-bottom: 20px;
            font-size: 0.9em;
            color: #666;
        }}
    </style>
</head>
<body>
    {header_html}
    {content}
</body>
</html>"""


def _render_table(lines: list[str]) -> str:
    """Render markdown table lines to HTML table."""
    if len(lines) < 2:
        return '\n'.join(lines)
    
    rows = []
    for i, line in enumerate(lines):
        cells = [c.strip() for c in line.strip('|').split('|')]
        if i == 1 and all(c.replace('-', '').replace(':', '').strip() == '' for c in cells):
            continue  # Skip separator row
        tag = 'th' if i == 0 else 'td'
        row = ''.join(f'<{tag}>{c}</{tag}>' for c in cells)
        rows.append(f'<tr>{row}</tr>')
    
    return f'<table>{"".join(rows)}</table>'


async def docs_endpoint(request):
    """Serve the design documentation as HTML."""
    if not _DESIGN_DOC_PATH.exists():
        return HTMLResponse(
            content="<h1>Documentation not found</h1><p>DESIGN-DOC.md is missing.</p>",
            status_code=404
        )
    
    markdown_content = _DESIGN_DOC_PATH.read_text(encoding="utf-8")
    html_content = _render_markdown_to_html(markdown_content, "CX Platform Agent - Design Doc")
    return HTMLResponse(content=html_content)


# ---------------------------------------------------------------------------
# Knowledge Base endpoint - serves KB files as HTML
# ---------------------------------------------------------------------------

def _build_kb_index() -> dict[str, Path]:
    """Build an index mapping filenames to their paths."""
    index = {}
    if _KB_SOURCE_DIR.exists():
        for file_path in _KB_SOURCE_DIR.glob("*.md"):
            # Skip hidden files (._filename)
            if file_path.name.startswith("._"):
                continue
            # Index by filename (with and without extension)
            index[file_path.name] = file_path
            index[file_path.stem] = file_path
    return index

# Build index at module load time
_KB_INDEX = _build_kb_index()


async def kb_file_endpoint(request):
    """Serve a knowledge base file as HTML."""
    filename = request.path_params.get("filename", "")
    
    if not filename:
        # List all available KB files
        files = sorted([f for f in _KB_INDEX.keys() if f.endswith(".md")])
        file_list = "\n".join(f'<li><a href="/kb/{f}">{f}</a></li>' for f in files)
        return HTMLResponse(content=f"""
<!DOCTYPE html>
<html>
<head>
    <title>Knowledge Base Index</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; max-width: 800px; margin: 40px auto; padding: 20px; }}
        h1 {{ color: #0d274d; border-bottom: 2px solid #049fd9; padding-bottom: 10px; }}
        ul {{ list-style: none; padding: 0; }}
        li {{ padding: 8px 0; border-bottom: 1px solid #eee; }}
        a {{ color: #049fd9; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
    </style>
</head>
<body>
    <h1>📚 CX Knowledge Base</h1>
    <p>Available documents:</p>
    <ul>{file_list}</ul>
    <p><a href="/">← Back to Chat</a></p>
</body>
</html>
        """)
    
    # Clean the filename - handle URL encoded characters
    import urllib.parse
    filename = urllib.parse.unquote(filename)
    
    # Look up in index
    file_path = _KB_INDEX.get(filename)
    
    if not file_path or not file_path.exists():
        # Try adding .md extension
        file_path = _KB_INDEX.get(filename + ".md")
    
    if not file_path or not file_path.exists():
        log.warning("KB file not found: %s", filename)
        return HTMLResponse(
            content=f"""
<!DOCTYPE html>
<html>
<head><title>Not Found</title></head>
<body>
    <h1>Document Not Found</h1>
    <p>The document <code>{filename}</code> was not found in the knowledge base.</p>
    <p><a href="/kb/">View all documents</a> | <a href="/">Back to Chat</a></p>
</body>
</html>
            """,
            status_code=404
        )
    
    # Read and render the markdown file
    markdown_content = file_path.read_text(encoding="utf-8")
    title = file_path.stem.replace("-", " ").replace("_", " ").title()
    html_content = _render_markdown_to_html(markdown_content, title, is_kb_doc=True)
    return HTMLResponse(content=html_content)


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

@click.command()
@click.option("--host", default="localhost", show_default=True, help="Bind host")
@click.option("--port", default=8080, show_default=True, help="Bind port")
@click.option("--public-url", default=None, help="Public URL for agent card (e.g., https://cx-agent.example.com)")
def main(host: str, port: int, public_url: str | None) -> None:
    """Start the Cisco CX Knowledge Base A2A agent server."""
    _check_env()

    # ── Agent card & skill definition ────────────────────────────────────────
    skill = AgentSkill(
        id="cx_knowledge_base",
        name="Cisco CX Knowledge Base",
        description=(
            "Answers questions about Cisco's Customer Experience (CX) organization "
            "using a verified internal knowledge base. Covers CX org structure and "
            "leadership, Professional Services and Support Services portfolio, CX "
            "Engineering platforms and tools, the Cisco IQ platform, key people "
            "directory, and a full CX glossary."
        ),
        tags=[
            "cisco", "cx", "customer-experience", "onboarding",
            "knowledge-base", "org-structure", "service-portfolio",
            "cisco-iq", "cx-engineering", "glossary",
        ],
        examples=[
            "Who leads CX Engineering?",
            "What is the difference between Cisco Professional Services Subscription and Transactional?",
            "What does AVF stand for and what does it do?",
            "Give me an overview of the Cisco IQ platform",
            "Who is Liz Centoni and what does she own?",
            "What are the CX service portfolio offers available after the December 2025 rebrand?",
        ],
    )

    # Determine agent URL: use public URL if provided, otherwise construct from host/port
    if public_url:
        agent_url = public_url.rstrip('/') + '/'
    else:
        # Check for AGENT_PUBLIC_URL environment variable
        env_url = os.getenv("AGENT_PUBLIC_URL")
        if env_url:
            agent_url = env_url.rstrip('/') + '/'
        else:
            agent_url = f"http://{host}:{port}/"

    agent_card = AgentCard(
        name="CX Knowledge Base Agent",
        description=(
            "Cisco CX onboarding assistant for new senior hires. Answers questions "
            "about the CX org, service portfolio, CX Engineering, Cisco IQ, and key "
            "people — using a verified internal KB, not model training data."
        ),
        url=agent_url,
        version="1.0.0",
        default_input_modes=CXAgent.SUPPORTED_CONTENT_TYPES,
        default_output_modes=CXAgent.SUPPORTED_CONTENT_TYPES,
        capabilities=AgentCapabilities(streaming=True, push_notifications=True),
        skills=[skill],
    )

    # ── A2A request handler ───────────────────────────────────────────────────
    httpx_client = httpx.AsyncClient()
    push_config_store = InMemoryPushNotificationConfigStore()
    push_sender = BasePushNotificationSender(
        httpx_client=httpx_client,
        config_store=push_config_store,
    )
    request_handler = DefaultRequestHandler(
        agent_executor=CXAgentExecutor(),
        task_store=InMemoryTaskStore(),
        push_config_store=push_config_store,
        push_sender=push_sender,
    )

    # ── Starlette app with OAuth2 middleware ──────────────────────────────────
    server = A2AStarletteApplication(agent_card=agent_card, http_handler=request_handler)
    app = server.build()
    
    # Add /docs route for design documentation
    app.routes.append(Route("/docs", docs_endpoint))
    
    # Add /kb routes for knowledge base files
    app.routes.append(Route("/kb/", kb_file_endpoint))  # Index
    app.routes.append(Route("/kb/{filename:path}", kb_file_endpoint))  # Individual files
    
    log.info("Loaded %d KB files into index", len([k for k in _KB_INDEX.keys() if k.endswith(".md")]))
    
    # Add CORS middleware for browser access
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, specify your frontend domain
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    app.add_middleware(
        OAuth2Middleware,
        agent_card=agent_card,
        # Discovery endpoints and docs are always public — Circuit needs them for registration
        public_paths=["/.well-known/agent.json", "/.well-known/agent-card.json", "/docs", "/kb/", "/kb"],
    )

    log.info("Starting CX Knowledge Base agent on http://%s:%d", host, port)
    log.info("Agent card available at http://%s:%d/.well-known/agent.json", host, port)
    log.info("Documentation available at http://%s:%d/docs", host, port)
    log.info("Knowledge Base available at http://%s:%d/kb/", host, port)
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    main()

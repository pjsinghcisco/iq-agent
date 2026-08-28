#!/usr/bin/env python3
"""
circuit-proxy-server.py — Local proxy server for Circuit Directory queries

This server runs on your Mac and handles Circuit Directory queries for the
EC2-deployed agent. Since Circuit cookies are IP-bound, the Mac (where you
authenticated) must make the actual Circuit API calls.

Architecture:
    [EC2 Agent] ──HTTP POST──> [Mac:9090 proxy] ──Circuit API──> [circuit.cisco.com]
                                     │
                               Uses local cookie
                               (~/.circuit/cookie)

Usage:
    python circuit-proxy-server.py                    # Start on port 9090
    python circuit-proxy-server.py --port 8888        # Custom port
    python circuit-proxy-server.py --host 0.0.0.0     # Listen on all interfaces

The EC2 agent's circuit_client.py should be configured to call this proxy
instead of Circuit directly when CIRCUIT_PROXY_URL is set.

Security:
    - Only accepts requests from EC2's IP (configurable via ALLOWED_IPS)
    - Requires API key header (X-Circuit-Proxy-Key)
"""

import argparse
import asyncio
import json
import logging
import os
import sys
from pathlib import Path

# Add circuit-mcp to path
CIRCUIT_MCP_PATH = Path(__file__).parent.parent.parent / "circuit-mcp"
if CIRCUIT_MCP_PATH.exists():
    sys.path.insert(0, str(CIRCUIT_MCP_PATH))

from aiohttp import web

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s — %(message)s"
)
log = logging.getLogger("circuit-proxy")

# Configuration
COOKIE_PATH = Path.home() / ".circuit" / "cookie"
USERID_PATH = Path.home() / ".circuit" / "userid"
ALLOWED_IPS = os.environ.get("ALLOWED_IPS", "100.52.218.42,127.0.0.1").split(",")
API_KEY = os.environ.get("CIRCUIT_PROXY_KEY", "")  # Set this for security


def get_client_ip(request: web.Request) -> str:
    """Get client IP from request, handling proxies."""
    forwarded = request.headers.get("X-Forwarded-For")
    if forwarded:
        return forwarded.split(",")[0].strip()
    peername = request.transport.get_extra_info("peername")
    return peername[0] if peername else "unknown"


def check_auth(request: web.Request) -> tuple[bool, str]:
    """Check if request is authorized."""
    client_ip = get_client_ip(request)
    
    # Check IP whitelist
    if client_ip not in ALLOWED_IPS and "0.0.0.0" not in ALLOWED_IPS:
        return False, f"IP {client_ip} not in allowed list"
    
    # Check API key if configured
    if API_KEY:
        provided_key = request.headers.get("X-Circuit-Proxy-Key", "")
        if provided_key != API_KEY:
            return False, "Invalid or missing API key"
    
    return True, ""


async def health_handler(request: web.Request) -> web.Response:
    """Health check endpoint."""
    cookie_exists = COOKIE_PATH.exists()
    cookie_valid = False
    if cookie_exists:
        cookie = COOKIE_PATH.read_text().strip()
        cookie_valid = cookie.startswith("s%3A") and len(cookie) > 30
    
    return web.json_response({
        "status": "ok",
        "cookie_exists": cookie_exists,
        "cookie_valid": cookie_valid,
        "cookie_path": str(COOKIE_PATH),
    })


async def query_handler(request: web.Request) -> web.Response:
    """Handle Circuit Directory query requests."""
    # Auth check
    authorized, error = check_auth(request)
    if not authorized:
        log.warning("Unauthorized request: %s", error)
        return web.json_response({"error": error}, status=403)
    
    try:
        body = await request.json()
    except json.JSONDecodeError:
        return web.json_response({"error": "Invalid JSON"}, status=400)
    
    query = body.get("query", "").strip()
    if not query:
        return web.json_response({"error": "Missing 'query' field"}, status=400)
    
    log.info("Processing query: %s...", query[:50])
    
    # Check cookie
    if not COOKIE_PATH.exists():
        return web.json_response({
            "error": "Cookie not found. Run circuit_login on Mac."
        }, status=503)
    
    cookie = COOKIE_PATH.read_text().strip()
    if not cookie.startswith("s%3A"):
        return web.json_response({
            "error": "Invalid cookie format. Re-authenticate."
        }, status=503)
    
    # Get userid
    if USERID_PATH.exists():
        userid = USERID_PATH.read_text().strip()
    else:
        userid = os.environ.get("USER", "unknown")
    
    # Execute query using circuit_cli
    try:
        from circuit_cli import stream_chat, build_payload, new_session_id
        
        session_id = new_session_id(userid)
        
        # Prefix query for Directory MCP routing
        directory_query = f"Using Cisco Directory MCP, {query}"
        
        payload = build_payload(
            prompt=directory_query,
            session_id=session_id,
            model="default",
            deep_research=False,
            agent_id=None,
            agent_name=None,
        )
        
        # Run sync function in executor
        loop = asyncio.get_running_loop()
        response = await loop.run_in_executor(
            None,
            lambda: stream_chat(cookie, payload, show_thinking=False)
        )
        
        log.info("Query successful, response length: %d", len(response) if response else 0)
        
        return web.json_response({
            "success": True,
            "response": response or "",
            "source": "cisco-directory",
        })
        
    except Exception as e:
        log.error("Query failed: %s", e)
        return web.json_response({
            "error": str(e),
            "error_type": type(e).__name__,
        }, status=500)


async def cookie_handler(request: web.Request) -> web.Response:
    """Get current cookie status or update cookie."""
    authorized, error = check_auth(request)
    if not authorized:
        return web.json_response({"error": error}, status=403)
    
    if request.method == "GET":
        # Return cookie status
        if not COOKIE_PATH.exists():
            return web.json_response({
                "exists": False,
                "path": str(COOKIE_PATH),
            })
        
        cookie = COOKIE_PATH.read_text().strip()
        return web.json_response({
            "exists": True,
            "valid": cookie.startswith("s%3A"),
            "preview": f"{cookie[:20]}...{cookie[-10:]}" if len(cookie) > 30 else cookie,
            "path": str(COOKIE_PATH),
        })
    
    elif request.method == "POST":
        # Update cookie
        try:
            body = await request.json()
            new_cookie = body.get("cookie", "").strip()
            
            if not new_cookie.startswith("s%3A"):
                return web.json_response({
                    "error": "Invalid cookie format (should start with s%3A)"
                }, status=400)
            
            COOKIE_PATH.parent.mkdir(parents=True, exist_ok=True)
            COOKIE_PATH.write_text(new_cookie)
            
            log.info("Cookie updated")
            return web.json_response({"success": True, "message": "Cookie saved"})
            
        except Exception as e:
            return web.json_response({"error": str(e)}, status=500)


def create_app() -> web.Application:
    """Create the aiohttp application."""
    app = web.Application()
    
    app.router.add_get("/health", health_handler)
    app.router.add_post("/query", query_handler)
    app.router.add_get("/cookie", cookie_handler)
    app.router.add_post("/cookie", cookie_handler)
    
    return app


def main():
    parser = argparse.ArgumentParser(description="Circuit Directory Proxy Server")
    parser.add_argument("--host", default="0.0.0.0", help="Host to bind to")
    parser.add_argument("--port", type=int, default=9090, help="Port to listen on")
    args = parser.parse_args()
    
    log.info("=" * 60)
    log.info("Circuit Directory Proxy Server")
    log.info("=" * 60)
    log.info("  Host: %s", args.host)
    log.info("  Port: %s", args.port)
    log.info("  Cookie path: %s", COOKIE_PATH)
    log.info("  Allowed IPs: %s", ALLOWED_IPS)
    log.info("  API key: %s", "configured" if API_KEY else "NOT SET (insecure!)")
    log.info("=" * 60)
    
    if not API_KEY:
        log.warning("No CIRCUIT_PROXY_KEY set. Set it for security!")
    
    app = create_app()
    web.run_app(app, host=args.host, port=args.port)


if __name__ == "__main__":
    main()

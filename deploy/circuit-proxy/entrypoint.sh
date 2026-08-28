#!/bin/bash
# entrypoint.sh — Start Circuit auth daemon and proxy server
#
# This script:
# 1. Starts the Circuit auth daemon in the background (for automatic cookie refresh)
# 2. Runs the proxy server in the foreground

set -e

echo "=========================================="
echo "Circuit Directory Proxy Server"
echo "=========================================="
echo "Email: ${CIRCUIT_EMAIL:-shubtyag@cisco.com}"
echo "Cookie path: /root/.circuit/cookie"
echo "Proxy port: 9090"
echo "=========================================="

# Check if circuit-mcp is available
if [ ! -d "/app/circuit-mcp" ]; then
    echo "WARNING: circuit-mcp not mounted at /app/circuit-mcp"
    echo "Auth daemon will not be available."
else
    export PYTHONPATH="/app/circuit-mcp:$PYTHONPATH"
    echo "circuit-mcp loaded from /app/circuit-mcp"
fi

# Check if cookie exists and is valid
if [ -f "/root/.circuit/cookie" ]; then
    COOKIE=$(cat /root/.circuit/cookie)
    if [[ "$COOKIE" == s%3A* ]]; then
        echo "Existing cookie found (valid format)"
    else
        echo "WARNING: Cookie file exists but has invalid format"
    fi
else
    echo "WARNING: No cookie file found at /root/.circuit/cookie"
    echo "You need to authenticate first. See README for instructions."
fi

# Start auth daemon in background if circuit-mcp is available and AUTO_REFRESH is enabled
if [ "${AUTO_REFRESH:-false}" = "true" ] && [ -d "/app/circuit-mcp" ]; then
    echo "Starting Circuit auth daemon for automatic cookie refresh..."
    python /app/circuit-mcp/circuit_auth_daemon.py \
        --email "${CIRCUIT_EMAIL:-shubtyag@cisco.com}" \
        --headless \
        --interval 43200 \
        &
    AUTH_PID=$!
    echo "Auth daemon started (PID: $AUTH_PID)"
fi

# Start the proxy server
echo "Starting Circuit proxy server on port 9090..."
exec python /app/circuit-proxy-server.py --host 0.0.0.0 --port 9090

#!/bin/bash
# circuit-auth-and-sync.sh — Run circuit_login and sync cookie to EC2
#
# This script is designed to be run by launchd (macOS) to keep the Circuit
# cookie fresh and synced to EC2. It:
# 1. Runs circuit_login to refresh the cookie (opens browser if needed for Duo)
# 2. Syncs the cookie to EC2
#
# The script uses the circuit-mcp library's circuit_login function which
# handles the browser-based Duo authentication automatically.
#
# Usage:
#   ./circuit-auth-and-sync.sh              # One-shot auth + sync
#   ./circuit-auth-and-sync.sh --daemon     # Run in daemon mode (every 30 min)

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CIRCUIT_MCP_DIR="${SCRIPT_DIR}/../../circuit-mcp"
SYNC_SCRIPT="${SCRIPT_DIR}/cookie-sync-to-ec2.sh"
LOG_FILE="${HOME}/.cache/circuit-auth-sync/daemon.log"
INTERVAL_SECONDS=1800  # 30 minutes

# Create log directory
mkdir -p "$(dirname "$LOG_FILE")"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

run_circuit_login() {
    log "Running circuit_login..."
    
    # Check if circuit-mcp venv exists
    if [ ! -d "$CIRCUIT_MCP_DIR/.venv" ]; then
        log "ERROR: circuit-mcp venv not found at $CIRCUIT_MCP_DIR/.venv"
        return 1
    fi
    
    # Run circuit_auth.login() via the MCP server's Python environment
    # This opens a browser window for Duo auth if needed
    cd "$CIRCUIT_MCP_DIR"
    
    # Use the circuit_auth module directly to do browser-based login
    .venv/bin/python -c "
import asyncio
from circuit_auth import login

async def main():
    try:
        cookie = await login()
        if cookie:
            print('Login successful!')
            print(f'Cookie starts with: {cookie[:30]}...')
            return True
        else:
            print('Login failed: no cookie returned')
            return False
    except Exception as e:
        print(f'Error: {e}')
        return False

result = asyncio.run(main())
exit(0 if result else 1)
" 2>&1 | tee -a "$LOG_FILE"
    
    return ${PIPESTATUS[0]}
}

sync_to_ec2() {
    log "Syncing cookie to EC2..."
    
    if [ -x "$SYNC_SCRIPT" ]; then
        "$SYNC_SCRIPT" 2>&1 | tee -a "$LOG_FILE"
    else
        log "WARN: Sync script not found or not executable: $SYNC_SCRIPT"
        log "WARN: Cookie will only be updated locally"
    fi
}

run_once() {
    log "=== Starting auth + sync cycle ==="
    
    if run_circuit_login; then
        log "Auth successful, syncing..."
        sync_to_ec2
        log "=== Cycle complete ==="
        return 0
    else
        log "Auth failed!"
        return 1
    fi
}

run_daemon() {
    log "Starting daemon mode (interval: ${INTERVAL_SECONDS}s)"
    
    while true; do
        run_once || log "Cycle failed, will retry next interval"
        log "Sleeping for ${INTERVAL_SECONDS} seconds..."
        sleep $INTERVAL_SECONDS
    done
}

# Parse arguments
case "${1:-}" in
    --daemon|-d)
        run_daemon
        ;;
    --help|-h)
        echo "Usage: $0 [OPTIONS]"
        echo ""
        echo "Options:"
        echo "  --daemon, -d    Run in daemon mode (refreshes every 30 min)"
        echo "  --help, -h      Show this help"
        echo ""
        echo "Without options, runs a single auth + sync cycle."
        ;;
    *)
        run_once
        ;;
esac

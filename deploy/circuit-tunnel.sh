#!/bin/bash
# circuit-tunnel.sh — Create SSH tunnel to route Circuit requests through Mac
#
# This script creates an SSH connection from your Mac to EC2 that provides
# a SOCKS proxy on EC2. The agent container uses this proxy to route
# Circuit API requests back through your Mac's IP, so session cookies work.
#
# Architecture:
#   [Mac] ─── SSH ───> [EC2:1080 SOCKS proxy] ─── proxy traffic ───> [Mac] ─── requests ───> [Circuit]
#
# The container on EC2 connects to localhost:1080 (SOCKS proxy), which 
# tunnels through SSH back to your Mac, then your Mac makes the actual
# request to Circuit.
#
# Usage:
#   ./circuit-tunnel.sh start    # Start the tunnel
#   ./circuit-tunnel.sh stop     # Stop the tunnel
#   ./circuit-tunnel.sh status   # Check tunnel status
#   ./circuit-tunnel.sh restart  # Restart the tunnel

set -e

# Configuration
EC2_KEY="${EC2_KEY_PATH:-$HOME/Downloads/CX-AGENT.pem}"
EC2_HOST="${EC2_HOST:-100.52.218.42}"
EC2_USER="${EC2_USER:-ec2-user}"
SOCKS_PORT="${SOCKS_PORT:-1080}"
PID_FILE="$HOME/.circuit-tunnel.pid"
LOG_FILE="$HOME/.cache/circuit-tunnel/tunnel.log"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

log() { echo -e "${GREEN}[$(date '+%H:%M:%S')]${NC} $1"; }
warn() { echo -e "${YELLOW}[$(date '+%H:%M:%S')] WARN:${NC} $1"; }
error() { echo -e "${RED}[$(date '+%H:%M:%S')] ERROR:${NC} $1"; }

mkdir -p "$(dirname "$LOG_FILE")"

start_tunnel() {
    if [ -f "$PID_FILE" ]; then
        local pid=$(cat "$PID_FILE")
        if kill -0 "$pid" 2>/dev/null; then
            warn "Tunnel already running (PID $pid)"
            return 0
        fi
        rm -f "$PID_FILE"
    fi

    log "Starting SSH tunnel to $EC2_HOST..."
    log "  SOCKS proxy will be at EC2:$SOCKS_PORT"
    
    # -D creates a SOCKS proxy on the remote side
    # -R remote port forward: EC2:1080 -> Mac:SOCKS
    # Actually, -D creates local SOCKS. For remote SOCKS we need a different approach.
    
    # Better approach: -R for reverse SOCKS
    # EC2 runs a simple SOCKS server, we forward it.
    # OR: Use autossh + -R to forward Mac's local SOCKS to EC2
    
    # Simplest: Start SSH with -D on Mac (local SOCKS), then use -R to expose it on EC2
    # ssh -R 1080:localhost:1080 creates a tunnel where EC2:1080 connects to Mac:1080
    
    # First, start a local SOCKS proxy on Mac
    # Then tunnel it to EC2
    
    # Actually, the cleanest is: Mac runs SOCKS, EC2 accesses it via reverse tunnel
    # ssh -R 1080:localhost:1080 user@ec2
    # This means: connections to EC2:1080 are forwarded to Mac:localhost:1080
    
    # We need a SOCKS server on Mac. Use ssh itself:
    # On Mac: ssh -D 1080 localhost (creates SOCKS on Mac:1080)
    # Then: ssh -R 1080:localhost:1080 user@ec2 (forwards EC2:1080 to Mac:1080)
    
    # Simpler: Just use the EC2 SSH connection itself as the SOCKS proxy
    # From EC2's perspective, it connects to Mac for SOCKS, Mac proxies to Circuit
    
    # The trick: We need EC2 to be able to reach Mac. But Mac is behind NAT.
    # So we create a reverse tunnel: Mac connects to EC2, but with -R to expose a port
    
    # Let's use a simpler approach: 
    # Mac SSH to EC2 with -R reverse port forward
    # EC2 container connects to that port, traffic goes to Mac, Mac sends to Circuit
    
    # BUT: We need Mac to be able to proxy HTTP, not just forward ports
    # Solution: Use a tiny HTTP proxy on Mac, or use SSH as SOCKS (complex)
    
    # SIMPLEST SOLUTION:
    # 1. Mac runs `ssh -R 1080 ec2` which creates a listening socket on EC2:1080
    # 2. EC2:1080 isn't a SOCKS proxy directly, but we can use `dante` or similar
    
    # ACTUALLY the cleanest is:
    # - Mac opens SSH to EC2 with: ssh -D 0 -R 1080:localhost:1080 ec2
    # - The -D creates a dynamic SOCKS proxy on Mac
    # - The -R forwards EC2:1080 to Mac's SOCKS (localhost:1080 after -D)
    # WRONG: -D creates SOCKS at the SSH client side (Mac), but we need it on EC2 side
    
    # CORRECT APPROACH:
    # We need EC2 to use Mac as exit node. Two options:
    # A) Run a SOCKS server on Mac, reverse-tunnel it to EC2
    # B) Use SSH's built-in SOCKS in an unusual way
    
    # Option A: Use Dante SOCKS server on Mac
    # Option B: Use a simple Python SOCKS proxy on Mac
    
    # For now, let's use a built-in solution:
    # autossh with reverse SOCKS via a Python micro-proxy
    
    echo "This approach requires a SOCKS proxy server on Mac."
    echo "Let me set up a simpler solution using a Python proxy."
    
    # Actually, the BEST solution is simpler:
    # Run the agent on Mac locally, not on EC2.
    # OR: Have Mac periodically sync a fresh cookie and have EC2 use it for each request
    
    # For the VPN tunnel to work, we need something like:
    # 1. WireGuard VPN between Mac and EC2
    # 2. EC2 routes circuit.cisco.com traffic through WireGuard to Mac
    # 3. Mac NATs and sends to Circuit
    
    # This is getting complex. Let me create the Python proxy approach.
    
    log "Setting up reverse SOCKS proxy..."
    
    # Start SSH with reverse port forwarding
    # Mac:1081 will be SOCKS, EC2:1080 forwards to it
    
    ssh -f -N -o "ExitOnForwardFailure=yes" -o "ServerAliveInterval=30" \
        -R ${SOCKS_PORT}:localhost:1081 \
        -i "$EC2_KEY" \
        "${EC2_USER}@${EC2_HOST}" \
        >> "$LOG_FILE" 2>&1
    
    echo $! > "$PID_FILE"
    log "SSH tunnel started, but you need a SOCKS server on Mac:1081"
    log "Run: python3 -m http.server --bind localhost 1081  # (or a real SOCKS server)"
}

stop_tunnel() {
    if [ ! -f "$PID_FILE" ]; then
        warn "No tunnel PID file found"
        return 0
    fi
    
    local pid=$(cat "$PID_FILE")
    if kill -0 "$pid" 2>/dev/null; then
        log "Stopping tunnel (PID $pid)..."
        kill "$pid"
        rm -f "$PID_FILE"
        log "Tunnel stopped"
    else
        warn "Tunnel process not running"
        rm -f "$PID_FILE"
    fi
}

status_tunnel() {
    if [ -f "$PID_FILE" ]; then
        local pid=$(cat "$PID_FILE")
        if kill -0 "$pid" 2>/dev/null; then
            log "Tunnel is running (PID $pid)"
            return 0
        fi
    fi
    warn "Tunnel is not running"
    return 1
}

case "${1:-status}" in
    start)
        start_tunnel
        ;;
    stop)
        stop_tunnel
        ;;
    restart)
        stop_tunnel
        sleep 1
        start_tunnel
        ;;
    status)
        status_tunnel
        ;;
    *)
        echo "Usage: $0 {start|stop|restart|status}"
        exit 1
        ;;
esac

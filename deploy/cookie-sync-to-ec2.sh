#!/bin/bash
# cookie-sync-to-ec2.sh — Sync Circuit cookie from Mac to EC2 after auth
#
# This script is meant to run on your Mac. It:
# 1. Checks if ~/.circuit/cookie exists and is valid
# 2. Uploads it to EC2
# 3. Restarts the container (optional)
#
# Usage:
#   ./cookie-sync-to-ec2.sh                    # Sync only
#   ./cookie-sync-to-ec2.sh --restart          # Sync and restart container
#   ./cookie-sync-to-ec2.sh --watch            # Watch for cookie changes and sync automatically
#
# Prerequisites:
#   - SSH key at ~/Downloads/CX-AGENT.pem (or set EC2_KEY_PATH)
#   - EC2 IP at 100.52.218.42 (or set EC2_HOST)

set -e

# Configuration - override via environment variables
EC2_KEY_PATH="${EC2_KEY_PATH:-$HOME/Downloads/CX-AGENT.pem}"
EC2_HOST="${EC2_HOST:-100.52.218.42}"
EC2_USER="${EC2_USER:-ec2-user}"
COOKIE_PATH="${COOKIE_PATH:-$HOME/.circuit/cookie}"
EC2_COOKIE_PATH="${EC2_COOKIE_PATH:-/opt/cx-agent/.circuit/cookie}"
CONTAINER_NAME="${CONTAINER_NAME:-cx-agent-prod}"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

log_info() { echo -e "${GREEN}[INFO]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }

check_prerequisites() {
    if [ ! -f "$EC2_KEY_PATH" ]; then
        log_error "SSH key not found at $EC2_KEY_PATH"
        log_error "Set EC2_KEY_PATH environment variable or create the key file"
        exit 1
    fi

    if [ ! -f "$COOKIE_PATH" ]; then
        log_error "Cookie not found at $COOKIE_PATH"
        log_error "Run 'circuit_login' first to authenticate"
        exit 1
    fi
}

validate_cookie_format() {
    local cookie=$(cat "$COOKIE_PATH" | tr -d '[:space:]')
    if [[ ! "$cookie" =~ ^s%3A ]]; then
        log_error "Invalid cookie format (should start with s%3A)"
        return 1
    fi
    log_info "Cookie format is valid"
    return 0
}

get_cookie_age() {
    local mtime=$(stat -f %m "$COOKIE_PATH" 2>/dev/null || stat -c %Y "$COOKIE_PATH" 2>/dev/null)
    local now=$(date +%s)
    local age=$((now - mtime))
    echo $age
}

sync_cookie() {
    local age=$(get_cookie_age)
    local age_min=$((age / 60))
    
    log_info "Cookie age: ${age_min} minutes"
    
    if [ $age_min -gt 45 ]; then
        log_warn "Cookie is over 45 minutes old - may expire soon!"
        log_warn "Consider running 'circuit_login' to refresh"
    fi

    log_info "Uploading cookie to EC2 ($EC2_HOST)..."
    
    scp -i "$EC2_KEY_PATH" -o StrictHostKeyChecking=no \
        "$COOKIE_PATH" \
        "${EC2_USER}@${EC2_HOST}:/tmp/new_cookie"
    
    ssh -i "$EC2_KEY_PATH" -o StrictHostKeyChecking=no \
        "${EC2_USER}@${EC2_HOST}" \
        "sudo cp /tmp/new_cookie $EC2_COOKIE_PATH && sudo chown ec2-user:ec2-user $EC2_COOKIE_PATH && rm /tmp/new_cookie"
    
    log_info "Cookie uploaded successfully!"
}

restart_container() {
    log_info "Restarting container ($CONTAINER_NAME)..."
    
    ssh -i "$EC2_KEY_PATH" -o StrictHostKeyChecking=no \
        "${EC2_USER}@${EC2_HOST}" \
        "docker restart $CONTAINER_NAME"
    
    log_info "Container restarted!"
}

test_circuit_on_ec2() {
    log_info "Testing Circuit Directory on EC2..."
    
    local result=$(ssh -i "$EC2_KEY_PATH" -o StrictHostKeyChecking=no \
        "${EC2_USER}@${EC2_HOST}" \
        "curl -s http://localhost:8080/admin/cookie 2>/dev/null")
    
    echo "$result" | python3 -c "
import sys, json
try:
    d = json.load(sys.stdin)
    print(f\"  Path: {d.get('path')}\")
    print(f\"  Valid: {d.get('valid')}\")
    print(f\"  Message: {d.get('message')}\")
except:
    print('  Could not parse response')
"
}

watch_and_sync() {
    log_info "Watching for cookie changes (Ctrl+C to stop)..."
    local last_mtime=""
    
    while true; do
        if [ -f "$COOKIE_PATH" ]; then
            local current_mtime=$(stat -f %m "$COOKIE_PATH" 2>/dev/null || stat -c %Y "$COOKIE_PATH" 2>/dev/null)
            
            if [ "$current_mtime" != "$last_mtime" ] && [ -n "$last_mtime" ]; then
                log_info "Cookie changed! Syncing to EC2..."
                sync_cookie
                test_circuit_on_ec2
            fi
            
            last_mtime=$current_mtime
        fi
        
        sleep 5
    done
}

# Parse arguments
RESTART=false
WATCH=false

for arg in "$@"; do
    case $arg in
        --restart|-r)
            RESTART=true
            ;;
        --watch|-w)
            WATCH=true
            ;;
        --help|-h)
            echo "Usage: $0 [OPTIONS]"
            echo ""
            echo "Options:"
            echo "  --restart, -r    Restart container after sync"
            echo "  --watch, -w      Watch for cookie changes and sync automatically"
            echo "  --help, -h       Show this help"
            echo ""
            echo "Environment variables:"
            echo "  EC2_KEY_PATH     Path to SSH key (default: ~/Downloads/CX-AGENT.pem)"
            echo "  EC2_HOST         EC2 hostname/IP (default: 100.52.218.42)"
            echo "  EC2_USER         EC2 username (default: ec2-user)"
            echo "  COOKIE_PATH      Local cookie path (default: ~/.circuit/cookie)"
            exit 0
            ;;
    esac
done

# Main
check_prerequisites
validate_cookie_format

if [ "$WATCH" = true ]; then
    watch_and_sync
else
    sync_cookie
    
    if [ "$RESTART" = true ]; then
        restart_container
    fi
    
    test_circuit_on_ec2
fi

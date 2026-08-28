#!/bin/bash
# refresh-circuit-cookie.sh — Refresh the Circuit session cookie
#
# This script helps you refresh the expired Circuit cookie.
# It opens a browser to circuit.cisco.com where you can authenticate,
# then extracts the cookie from browser DevTools.
#
# Usage:
#   ./refresh-circuit-cookie.sh        # Interactive mode
#   ./refresh-circuit-cookie.sh <cookie>  # Direct save mode

set -e

COOKIE_PATH="${HOME}/.circuit/cookie"
NEEDS_REAUTH="${HOME}/.circuit/needs-reauth"

echo "=========================================="
echo "Circuit Cookie Refresh Tool"
echo "=========================================="

if [ -n "$1" ]; then
    # Direct save mode - cookie provided as argument
    COOKIE="$1"
    
    if [[ ! "$COOKIE" =~ ^s%3A ]]; then
        echo "ERROR: Invalid cookie format. Cookie should start with 's%3A'"
        exit 1
    fi
    
    echo "$COOKIE" > "$COOKIE_PATH"
    rm -f "$NEEDS_REAUTH"
    echo "Cookie saved to $COOKIE_PATH"
    echo "Validating..."
    
    cd "$(dirname "$0")/.." 
    python3 -c "
import sys
sys.path.insert(0, 'app')
from circuit_client import validate_circuit_cookie
with open('$COOKIE_PATH') as f: 
    cookie = f.read().strip()
valid, msg = validate_circuit_cookie(cookie, check_api=True)
print(f'Valid: {valid}')
print(f'Message: {msg}')
if not valid:
    sys.exit(1)
"
    echo ""
    echo "Cookie refresh complete!"
    exit 0
fi

# Interactive mode
echo ""
echo "To refresh your Circuit cookie:"
echo ""
echo "1. Opening circuit.cisco.com in your browser..."
open "https://circuit.cisco.com/app/home"

echo ""
echo "2. Complete Duo authentication if prompted"
echo ""
echo "3. After login, open DevTools:"
echo "   - Press Cmd+Option+I (Mac) or F12 (Windows)"
echo "   - Go to: Application tab → Cookies → circuit.cisco.com"
echo "   - Find: cisco_brain_id_prod_v2"
echo "   - Copy the Value (starts with s%3A)"
echo ""
echo "4. Paste the cookie value below and press Enter:"
echo ""
read -p "Cookie value: " COOKIE

if [ -z "$COOKIE" ]; then
    echo "ERROR: No cookie provided"
    exit 1
fi

if [[ ! "$COOKIE" =~ ^s%3A ]]; then
    echo "ERROR: Invalid cookie format. Cookie should start with 's%3A'"
    exit 1
fi

# Save the cookie
mkdir -p "$(dirname "$COOKIE_PATH")"
echo "$COOKIE" > "$COOKIE_PATH"
rm -f "$NEEDS_REAUTH"

echo ""
echo "Cookie saved to $COOKIE_PATH"
echo ""
echo "Validating cookie against Circuit API..."

cd "$(dirname "$0")/.."
python3 -c "
import sys
sys.path.insert(0, 'app')
from circuit_client import validate_circuit_cookie
with open('$COOKIE_PATH') as f: 
    cookie = f.read().strip()
valid, msg = validate_circuit_cookie(cookie, check_api=True)
print(f'Valid: {valid}')
print(f'Message: {msg}')
if not valid:
    sys.exit(1)
"

echo ""
echo "Cookie refresh complete!"

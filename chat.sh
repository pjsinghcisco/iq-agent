#!/usr/bin/env bash
# chat.sh — start the CX agent server and open the interactive REPL
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# ── Load env vars ─────────────────────────────────────────────────────────────
if [[ -f .env ]]; then
  set -a
  # shellcheck disable=SC1091
  source .env
  set +a
else
  echo "ERROR: .env file not found. Copy .env.example to .env and fill in credentials."
  exit 1
fi

# ── Validate required vars ────────────────────────────────────────────────────
for var in CIRCUIT_LLM_API_APP_KEY CIRCUIT_LLM_API_CLIENT_ID CIRCUIT_LLM_API_CLIENT_SECRET CIRCUIT_LLM_API_ENDPOINT RAGAAS_SEARCH_API_KEY RAGAAS_SEARCH_CLIENT_ID RAGAAS_SEARCH_CLIENT_SECRET; do
  if [[ -z "${!var:-}" ]]; then
    echo "ERROR: $var is not set in .env"
    exit 1
  fi
done

PYTHON=".venv/bin/python"
PORT=8080

# ── Check venv ────────────────────────────────────────────────────────────────
if [[ ! -f "$PYTHON" ]]; then
  echo "ERROR: .venv not found. Run: python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt"
  exit 1
fi

# ── Kill any existing server on the port ─────────────────────────────────────
if lsof -ti :"$PORT" &>/dev/null; then
  echo "→ Stopping existing server on port $PORT..."
  lsof -ti :"$PORT" | xargs kill -9 2>/dev/null || true
  sleep 1
fi

# ── Start server in background ────────────────────────────────────────────────
echo "→ Starting CX agent server on port $PORT..."
"$PYTHON" -m app --host 0.0.0.0 --port "$PORT" \
  >> /tmp/cx-agent.log 2>&1 &
SERVER_PID=$!

# ── Wait for server to be ready ───────────────────────────────────────────────
printf "→ Waiting for server"
for i in $(seq 1 20); do
  if curl -sf "http://localhost:$PORT/.well-known/agent.json" &>/dev/null; then
    echo " ready."
    break
  fi
  printf "."
  sleep 0.5
  if [[ $i -eq 20 ]]; then
    echo ""
    echo "ERROR: Server did not start in time. Check /tmp/cx-agent.log"
    kill "$SERVER_PID" 2>/dev/null || true
    exit 1
  fi
done

# ── Cleanup on exit ───────────────────────────────────────────────────────────
cleanup() {
  echo ""
  echo "→ Shutting down server (pid $SERVER_PID)..."
  kill "$SERVER_PID" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

# ── Launch REPL (or single question) ─────────────────────────────────────────
if [[ $# -gt 0 ]]; then
  "$PYTHON" cx.py "$*"
else
  "$PYTHON" cx.py
fi

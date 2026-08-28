# Circuit Directory Proxy Server
# Runs on your Mac to handle Circuit API requests from the remote CX Agent.
# Circuit cookies are IP-bound, so this proxy makes requests using your
# authenticated session while the agent runs on a different IP (EC2).

FROM python:3.12-slim

LABEL maintainer="shubtyag@cisco.com"
LABEL description="Circuit Directory Proxy for CX Agent cross-IP deployment"

# Install system dependencies for Playwright
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright and Chromium for auth daemon
RUN pip install playwright && playwright install chromium && playwright install-deps chromium

# Copy proxy server and scripts
COPY ../circuit-proxy-server.py /app/circuit-proxy-server.py
COPY entrypoint.sh /app/entrypoint.sh
RUN chmod +x /app/entrypoint.sh

# Create circuit directory
RUN mkdir -p /root/.circuit

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:9090/health || exit 1

EXPOSE 9090

ENTRYPOINT ["/app/entrypoint.sh"]

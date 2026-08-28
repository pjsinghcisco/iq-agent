# Deployment Guide

## Scope

This guide covers deploying the CX Knowledge Base Agent as an LLM-backed A2A service.

## Prerequisites

- Docker and Docker Compose installed on target host.
- Valid Cisco LLM gateway credentials.
- Public URL or reachable host for agent registration.

## 1. Configure Environment

Create `.env` from template and set:

- `CIRCUIT_LLM_API_APP_KEY`
- `CIRCUIT_LLM_API_CLIENT_ID`
- `CIRCUIT_LLM_API_CLIENT_SECRET`
- `CIRCUIT_LLM_API_ENDPOINT`

Optional values:

- `CIRCUIT_LLM_API_MODEL_NAME`
- `CIRCUIT_LLM_API_VERSION`
- `AGENT_PUBLIC_URL`

If token validation is required after registration, also set:

- `JWKS_URI`
- `AUDIENCE`
- `ISSUER`
- `CIRCUIT_CLIENT_ID`

## 2. Build Image

```bash
./build.sh latest
```

## 3. Run Service

Development:

```bash
docker compose up --build
```

Production:

```bash
docker compose -f docker-compose.prod.yml up -d --build
```

## 4. Verify

Agent card:

```bash
curl -s http://localhost:8080/.well-known/agent.json
```

Docs endpoint:

```bash
curl -s http://localhost:8080/docs
```

## 5. Register Agent

1. Expose the service via public URL.
2. Register the agent card URL in Circuit:
   - `https://<your-host>/.well-known/agent.json`
3. Add provided JWT validation values and restart if required.

## Troubleshooting

- Service not starting:
  - Check container logs.
  - Confirm required env vars are present.
- Agent card unavailable:
  - Verify port mapping and healthcheck status.
- Auth failures:
  - Confirm `JWKS_URI`, `AUDIENCE`, `ISSUER`, and `CIRCUIT_CLIENT_ID` values.

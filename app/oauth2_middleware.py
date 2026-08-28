import json
import os
import logging

import jwt
from jwt import InvalidTokenError
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse, PlainTextResponse

from a2a.types import AgentCard
from JwksCache import JwksCache

log = logging.getLogger(__name__)

CLOCK_SKEW_LEEWAY = 10
ALGORITHMS = ["RS256"]

# These are set after Circuit L1 approval — loaded from env at startup.
JWKS_URI = os.environ.get("JWKS_URI", "")
AUDIENCE = os.environ.get("AUDIENCE", "")
ISSUER = os.environ.get("ISSUER", "")
CIRCUIT_CLIENT_ID = os.environ.get("CIRCUIT_CLIENT_ID", "")

_jwks_cache = JwksCache(JWKS_URI) if JWKS_URI else None


# ---------------------------------------------------------------------------
# Public-key builder (RSA + EC)
# ---------------------------------------------------------------------------

def _public_key_from_jwk(jwk: dict):
    kty = jwk.get("kty")
    if kty == "RSA":
        return jwt.algorithms.RSAAlgorithm.from_jwk(json.dumps(jwk))
    if kty == "EC":
        return jwt.algorithms.ECAlgorithm.from_jwk(json.dumps(jwk))
    raise ValueError(f"Unsupported JWK key type: {kty}")


# ---------------------------------------------------------------------------
# Token verification
# ---------------------------------------------------------------------------

def verify_token(token: str) -> bool:
    """
    Validate a Circuit-issued JWT:
      - Signature verified against JWKS
      - iss, aud, exp, nbf all checked
      - cid claim must match CIRCUIT_CLIENT_ID
    Returns True only if every check passes.
    """
    if _jwks_cache is None:
        log.warning("JWKS_URI not configured — token validation skipped")
        return False

    try:
        header = jwt.get_unverified_header(token)
    except InvalidTokenError:
        log.warning("Malformed JWT header")
        return False

    kid = header.get("kid")
    if not kid:
        log.warning("JWT missing 'kid' header")
        return False

    jwk = _jwks_cache.get_jwk(kid)
    if not jwk:
        log.warning("Unknown signing key kid=%s", kid)
        return False

    try:
        public_key = _public_key_from_jwk(jwk)
        payload = jwt.decode(
            token,
            public_key,
            algorithms=ALGORITHMS,
            audience=AUDIENCE,
            issuer=ISSUER,
            options={
                "require": ["exp", "iss", "aud"],
                "verify_signature": True,
                "verify_exp": True,
                "verify_nbf": True,
                "verify_iss": True,
                "verify_aud": True,
            },
            leeway=CLOCK_SKEW_LEEWAY,
        )
    except InvalidTokenError as exc:
        log.warning("Token validation failed: %s", exc)
        return False
    except Exception as exc:
        log.warning("Token verification error: %s", exc)
        return False

    cid = payload.get("cid", "")
    if cid != CIRCUIT_CLIENT_ID:
        log.warning("Token cid '%s' does not match expected client ID", cid)
        return False

    return True


# ---------------------------------------------------------------------------
# Starlette middleware
# ---------------------------------------------------------------------------

class OAuth2Middleware(BaseHTTPMiddleware):
    """
    Authenticates A2A requests using Circuit OAuth2 bearer tokens.

    Public paths (agent-card discovery endpoints) bypass authentication.
    Token validation is enabled once CIRCUIT_CLIENT_ID is set — i.e. after
    the agent is registered and L1-approved in the Circuit UI.
    """

    def __init__(self, app, agent_card: AgentCard = None, public_paths: list[str] = None):
        super().__init__(app)
        self.agent_card = agent_card
        self.public_paths = set(public_paths or [])

    async def dispatch(self, request: Request, call_next):
        path = request.url.path

        # Always allow discovery endpoints
        if path in self.public_paths:
            return await call_next(request)

        # If CIRCUIT_CLIENT_ID is not yet set, run without auth (dev / pre-registration mode)
        if not CIRCUIT_CLIENT_ID:
            log.debug("CIRCUIT_CLIENT_ID not set — running in unauthenticated dev mode")
            return await call_next(request)

        # --- OAuth2 bearer token validation ---
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            log.warning("Missing or malformed Authorization header")
            return self._unauthorized("Missing or malformed Authorization header.", request)

        token = auth_header.split("Bearer ", 1)[1]
        try:
            if not verify_token(token):
                log.warning("Invalid or expired access token")
                return self._unauthorized("Invalid or expired access token.", request)
        except Exception as exc:
            log.error("Auth dispatch error: %s", exc, exc_info=True)
            return self._forbidden(f"Authentication failed: {exc}", request)

        return await call_next(request)

    # ------------------------------------------------------------------
    # Error responses
    # ------------------------------------------------------------------

    def _unauthorized(self, reason: str, request: Request):
        if "text/event-stream" in request.headers.get("accept", ""):
            return PlainTextResponse(
                f"error unauthorized: {reason}", status_code=401, media_type="text/event-stream"
            )
        return JSONResponse({"error": "unauthorized", "reason": reason}, status_code=401)

    def _forbidden(self, reason: str, request: Request):
        if "text/event-stream" in request.headers.get("accept", ""):
            return PlainTextResponse(
                f"error forbidden: {reason}", status_code=403, media_type="text/event-stream"
            )
        return JSONResponse({"error": "forbidden", "reason": reason}, status_code=403)

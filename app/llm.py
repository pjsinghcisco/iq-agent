"""llm.py — Circuit LLM Gateway with Azure OpenAI fallback.

Primary: Cisco Circuit LLM Gateway (OAuth2 client credentials)
Fallback: Azure OpenAI direct API (if Circuit fails)

All data stays within Cisco infrastructure for restricted data compliance.
"""

import json
import os
import time
import logging
import requests
from langchain_openai import AzureChatOpenAI

logger = logging.getLogger(__name__)

# ── Circuit LLM Gateway (Primary) ─────────────────────────────────────────────
CIRCUIT_LLM_API_APP_KEY = os.environ.get("CIRCUIT_LLM_API_APP_KEY", "")
CIRCUIT_LLM_API_CLIENT_ID = os.environ.get("CIRCUIT_LLM_API_CLIENT_ID", "")
CIRCUIT_LLM_API_CLIENT_SECRET = os.environ.get("CIRCUIT_LLM_API_CLIENT_SECRET", "")
CIRCUIT_LLM_API_ENDPOINT = os.environ.get("CIRCUIT_LLM_API_ENDPOINT", "")
CIRCUIT_LLM_API_MODEL_NAME = os.environ.get("CIRCUIT_LLM_API_MODEL_NAME", "gpt-5-nano")
CIRCUIT_LLM_API_VERSION = os.environ.get("CIRCUIT_LLM_API_VERSION", "2025-01-01-preview")

# ── Azure OpenAI (Fallback) ───────────────────────────────────────────────────
AZURE_OPENAI_ENDPOINT = os.environ.get("AZURE_OPENAI_ENDPOINT", "")
AZURE_OPENAI_API_KEY = os.environ.get("AZURE_OPENAI_API_KEY_1") or os.environ.get("AZURE_OPENAI_API_KEY_2", "")
AZURE_OPENAI_DEPLOYMENT = os.environ.get("AZURE_OPENAI_DEPLOYMENT", "gpt-4o")
AZURE_OPENAI_API_VERSION = os.environ.get("AZURE_OPENAI_API_VERSION", "2025-01-01-preview")

# ── Token cache for Circuit OAuth2 ────────────────────────────────────────────
_circuit_access_token = None
_circuit_token_generated = 0


def _generate_circuit_bearer_token() -> str:
    """Fetch a new OAuth2 client-credentials bearer token from Cisco ID."""
    global _circuit_access_token, _circuit_token_generated
    
    url = "https://id.cisco.com/oauth2/default/v1/token"
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    payload = {
        "client_id": CIRCUIT_LLM_API_CLIENT_ID,
        "client_secret": CIRCUIT_LLM_API_CLIENT_SECRET,
        "grant_type": "client_credentials",
    }
    
    response = requests.post(url, data=payload, headers=headers, timeout=30)
    if response.status_code != 200:
        raise RuntimeError(
            f"Circuit token generation failed: {response.status_code} {response.text}"
        )
    
    _circuit_access_token = response.json()["access_token"]
    _circuit_token_generated = time.time()
    logger.info("Circuit LLM bearer token refreshed successfully")
    return _circuit_access_token


def _get_circuit_token() -> str:
    """Get a valid Circuit bearer token, refreshing if needed (token ~3600s lifetime)."""
    global _circuit_access_token, _circuit_token_generated
    
    # Refresh token if missing or within 100s of expiry
    if _circuit_access_token is None or (time.time() - _circuit_token_generated) > 3500:
        return _generate_circuit_bearer_token()
    
    return _circuit_access_token


def _get_circuit_llm() -> AzureChatOpenAI:
    """Return an AzureChatOpenAI instance configured for Circuit LLM Gateway."""
    token = _get_circuit_token()
    
    # Build the user JSON string with appkey
    user_json = json.dumps({"appkey": CIRCUIT_LLM_API_APP_KEY})
    
    return AzureChatOpenAI(
        deployment_name=CIRCUIT_LLM_API_MODEL_NAME,
        model_name=CIRCUIT_LLM_API_MODEL_NAME,
        azure_endpoint=CIRCUIT_LLM_API_ENDPOINT,
        default_headers={"client-id": CIRCUIT_LLM_API_CLIENT_ID},
        api_key=token,
        api_version=CIRCUIT_LLM_API_VERSION,
        model_kwargs={"user": user_json},
        temperature=0,
        streaming=True,
    )


def _get_azure_llm() -> AzureChatOpenAI:
    """Return an AzureChatOpenAI instance using direct API key auth (fallback)."""
    return AzureChatOpenAI(
        deployment_name=AZURE_OPENAI_DEPLOYMENT,
        model_name=AZURE_OPENAI_DEPLOYMENT,
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_key=AZURE_OPENAI_API_KEY,
        api_version=AZURE_OPENAI_API_VERSION,
        streaming=True,
    )


def _is_circuit_configured() -> bool:
    """Check if Circuit LLM credentials are properly configured."""
    return bool(
        CIRCUIT_LLM_API_APP_KEY 
        and CIRCUIT_LLM_API_CLIENT_ID 
        and CIRCUIT_LLM_API_CLIENT_SECRET 
        and CIRCUIT_LLM_API_ENDPOINT
        and CIRCUIT_LLM_API_APP_KEY != "unused-azure-override"
    )


def get_llm() -> AzureChatOpenAI:
    """Return an LLM instance. Tries Circuit first, falls back to Azure OpenAI."""
    
    if _is_circuit_configured():
        try:
            llm = _get_circuit_llm()
            logger.info(f"Using Circuit LLM Gateway (model: {CIRCUIT_LLM_API_MODEL_NAME})")
            return llm
        except Exception as e:
            logger.warning(f"Circuit LLM failed, falling back to Azure OpenAI: {e}")
    
    # Fallback to Azure OpenAI
    if AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY:
        logger.info(f"Using Azure OpenAI fallback (model: {AZURE_OPENAI_DEPLOYMENT})")
        return _get_azure_llm()
    
    raise RuntimeError("No LLM configured: both Circuit and Azure OpenAI credentials are missing")

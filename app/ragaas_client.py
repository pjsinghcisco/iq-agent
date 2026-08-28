from __future__ import annotations

import os
import time
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

import httpx


class RagaasError(RuntimeError):
    """Raised when RAGaaS ingestion or search fails."""


@dataclass
class RagaasResult:
    answer: str
    sources: list[str]
    raw: dict[str, Any]


def _pick_text_from_obj(obj: Any) -> str:
    if isinstance(obj, str):
        return obj
    if isinstance(obj, dict):
        for key in ("output_text", "answer", "response", "result", "output", "text", "message"):
            value = obj.get(key)
            if isinstance(value, str) and value.strip():
                return value.strip()
        for key in ("data", "payload"):
            nested = obj.get(key)
            text = _pick_text_from_obj(nested)
            if text:
                return text
    if isinstance(obj, list):
        for item in obj:
            text = _pick_text_from_obj(item)
            if text:
                return text
    return ""


def _extract_source_list(obj: Any) -> list[str]:
    out: list[str] = []

    def visit(node: Any) -> None:
        if isinstance(node, dict):
            for key in ("source", "url", "title", "id", "document_id"):
                value = node.get(key)
                if isinstance(value, str) and value.strip():
                    out.append(value.strip())
            for key in ("sources", "citations", "references", "docs", "documents", "context"):
                value = node.get(key)
                visit(value)
        elif isinstance(node, list):
            for item in node:
                visit(item)

    visit(obj)
    seen: set[str] = set()
    unique: list[str] = []
    for item in out:
        if item not in seen:
            seen.add(item)
            unique.append(item)
    return unique


class RagaasClient:
    """Client for RAGaaS search and text ingestion APIs."""

    def __init__(
        self,
        search_client_id: str,
        search_client_secret: str,
        search_api_key: str,
        ingest_client_id: str | None = None,
        ingest_client_secret: str | None = None,
        ingest_api_key: str | None = None,
        user_id: str | None = None,
        token_url: str = "https://id.cisco.com/oauth2/default/v1/token",
        chat_endpoint: str = "https://chat-ai.cisco.com/genai-rag/api/v2.0/ragaas",
        ingest_endpoint: str = "https://chat-ai.cisco.com/genai-rag/ingest/v1.0/ragaas_ingest",
        timeout_seconds: float = 30.0,
    ) -> None:
        if not search_client_id:
            raise ValueError("RAGaaS search client id is required")
        if not search_client_secret:
            raise ValueError("RAGaaS search client secret is required")
        if not search_api_key:
            raise ValueError("RAGaaS search api key is required")

        self.search_client_id = search_client_id
        self.search_client_secret = search_client_secret
        self.search_api_key = search_api_key

        self.ingest_client_id = ingest_client_id or ""
        self.ingest_client_secret = ingest_client_secret or ""
        self.ingest_api_key = ingest_api_key or ""

        self.user_id = user_id or os.environ.get("RAGAAS_USER_ID") or os.environ.get("USER", "cx-agent")
        self.token_url = token_url
        self.chat_endpoint = chat_endpoint
        self.ingest_endpoint = ingest_endpoint
        self.timeout_seconds = timeout_seconds

        self._search_token: str | None = None
        self._search_expiry: float = 0.0
        self._ingest_token: str | None = None
        self._ingest_expiry: float = 0.0

    @classmethod
    def from_env(cls) -> "RagaasClient":
        return cls(
            search_client_id=os.environ.get("RAGAAS_SEARCH_CLIENT_ID", "").strip(),
            search_client_secret=os.environ.get("RAGAAS_SEARCH_CLIENT_SECRET", "").strip(),
            search_api_key=os.environ.get("RAGAAS_SEARCH_API_KEY", "").strip(),
            ingest_client_id=os.environ.get("RAGAAS_INGEST_CLIENT_ID", "").strip() or None,
            ingest_client_secret=os.environ.get("RAGAAS_INGEST_CLIENT_SECRET", "").strip() or None,
            ingest_api_key=os.environ.get("RAGAAS_INGEST_API_KEY", "").strip() or None,
            user_id=os.environ.get("RAGAAS_USER_ID", "").strip() or None,
            token_url=os.environ.get("RAGAAS_TOKEN_URL", "https://id.cisco.com/oauth2/default/v1/token").strip(),
            chat_endpoint=os.environ.get(
                "RAGAAS_CHAT_ENDPOINT", "https://chat-ai.cisco.com/genai-rag/api/v2.0/ragaas"
            ).strip(),
            ingest_endpoint=os.environ.get(
                "RAGAAS_INGEST_ENDPOINT", "https://chat-ai.cisco.com/genai-rag/ingest/v1.0/ragaas_ingest"
            ).strip(),
            timeout_seconds=float(os.environ.get("RAGAAS_TIMEOUT_SECONDS", "30")),
        )

    async def _get_sso_token(self, client_id: str, client_secret: str) -> tuple[str, int]:
        payload = {
            "grant_type": "client_credentials",
            "client_id": client_id,
            "client_secret": client_secret,
        }
        headers = {"Content-Type": "application/x-www-form-urlencoded"}

        async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
            response = await client.post(self.token_url, data=payload, headers=headers)

        if response.status_code != 200:
            raise RagaasError(f"RAGaaS SSO token request failed: {response.status_code} {response.text}")

        data = response.json()
        token = data.get("access_token")
        expires_in = int(data.get("expires_in", 3600))
        if not token:
            raise RagaasError("RAGaaS SSO token response missing access_token")
        return token, expires_in

    async def _get_search_token(self) -> str:
        now = time.time()
        if self._search_token and now < self._search_expiry:
            return self._search_token

        token, expires_in = await self._get_sso_token(self.search_client_id, self.search_client_secret)
        self._search_token = token
        self._search_expiry = now + max(expires_in - 60, 60)
        return token

    async def _get_ingest_token(self) -> str:
        if not self.ingest_client_id or not self.ingest_client_secret:
            raise RagaasError("RAGaaS ingest credentials are not configured")

        now = time.time()
        if self._ingest_token and now < self._ingest_expiry:
            return self._ingest_token

        token, expires_in = await self._get_sso_token(self.ingest_client_id, self.ingest_client_secret)
        self._ingest_token = token
        self._ingest_expiry = now + max(expires_in - 60, 60)
        return token

    async def query(
        self,
        query: str,
        session_id: str | None = None,
        conversation_id: str | None = None,
        request_id: str | None = None,
        trace_id: str | None = None,
        user_id: str | None = None,
    ) -> RagaasResult:
        if not query.strip():
            return RagaasResult(answer="", sources=[], raw={})

        token = await self._get_search_token()
        payload = {
            "api_key": self.search_api_key,
            "user_id": user_id or self.user_id,
            "query": query,
            "chat_session_id": session_id or str(uuid.uuid4()),
            "chat_conversation_id": conversation_id or str(uuid.uuid4()),
            "chat_request_id": request_id or str(uuid.uuid4()),
            "trace_id": trace_id or str(uuid.uuid4()),
        }

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        }

        async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
            response = await client.post(self.chat_endpoint, json=payload, headers=headers)

        if response.status_code != 200:
            raise RagaasError(f"RAGaaS query failed: {response.status_code} {response.text}")

        try:
            data = response.json()
        except ValueError as exc:
            raise RagaasError("RAGaaS query returned non-JSON response") from exc

        answer = _pick_text_from_obj(data)
        sources = _extract_source_list(data)
        if not answer:
            raise RagaasError("RAGaaS response did not contain an answer text")

        return RagaasResult(answer=answer, sources=sources, raw=data)

    async def ingest_text(
        self,
        text: str,
        doc_id: str,
        doc_url: str,
        title: str,
        description: str,
        doctype: str = "markdown",
        action: str = "add",
        user_id: str | None = None,
        source: str | None = None,
    ) -> dict[str, Any]:
        if not text.strip():
            raise RagaasError("ingest_text called with empty text")
        if action not in {"add", "delete"}:
            raise RagaasError("action must be either 'add' or 'delete'")
        if not self.ingest_api_key:
            raise RagaasError("RAGaaS ingest API key is not configured")
        if not self.ingest_client_id:
            raise RagaasError("RAGaaS ingest client id is not configured")

        token = await self._get_ingest_token()
        now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

        payload = {
            "api_key": self.ingest_api_key,
            "user_id": user_id or self.user_id,
            "action": action,
            "text": text,
            "url": doc_url,
            "id": doc_id,
            "lastupdateddate": now_utc,
            "additional_metadata": {
                "title": title,
                "description": description,
                "source": source or doc_url,
                "status": "active",
                "locale": ["en_US"],
                "accesslevel": ["internal"],
                "docversion": 1,
                "doctype": doctype,
            },
        }

        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "client-id": self.ingest_client_id,
        }

        async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
            response = await client.post(self.ingest_endpoint, json=payload, headers=headers)

        if response.status_code not in (200, 201, 202):
            raise RagaasError(f"RAGaaS ingest failed: {response.status_code} {response.text}")

        try:
            return response.json()
        except ValueError:
            return {"status_code": response.status_code, "body": response.text}
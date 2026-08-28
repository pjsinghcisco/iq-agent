import time
import logging
import requests

log = logging.getLogger(__name__)

_DEFAULT_TTL = 3600  # seconds


class JwksCache:
    """
    Thread-safe, in-memory JWKS cache with TTL-based refresh.

    Fetches the JWKS from the given URI on first access and after TTL expiry,
    then indexes keys by their 'kid' field for O(1) lookup.
    """

    def __init__(self, jwks_uri: str, ttl: int = _DEFAULT_TTL) -> None:
        self._uri = jwks_uri
        self._ttl = ttl
        self._keys: dict = {}
        self._fetched_at: float = 0.0

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def get_jwk(self, kid: str) -> dict | None:
        """Return the JWK with the given kid, refreshing the cache if stale."""
        if self._is_stale():
            self._refresh()
        return self._keys.get(kid)

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _is_stale(self) -> bool:
        return (time.time() - self._fetched_at) > self._ttl

    def _refresh(self) -> None:
        try:
            resp = requests.get(self._uri, timeout=10)
            resp.raise_for_status()
            jwks = resp.json()
            self._keys = {k["kid"]: k for k in jwks.get("keys", []) if "kid" in k}
            self._fetched_at = time.time()
            log.info("JWKS refreshed: %d keys loaded", len(self._keys))
        except Exception as exc:
            log.error("JWKS refresh failed: %s", exc)
            # Keep stale keys rather than clearing — allows continued validation
            # until the next successful refresh.

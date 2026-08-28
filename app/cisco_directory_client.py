"""cisco_directory_client.py — Direct Cisco LDAP client for CX Agent.

Queries Cisco's LDAP directory directly using ldap3 library.
No Circuit dependency - uses service account authentication.

Authentication:
    Requires CISCO_LDAP_USER and CISCO_LDAP_PASSWORD environment variables.
    Must be a generic LDAP service account (personal credentials not supported).
"""

from __future__ import annotations

import asyncio
import logging
import os
from dataclasses import dataclass
from typing import Any

from ldap3 import Server, Connection, ALL, SUBTREE
from ldap3.utils.conv import escape_filter_chars

log = logging.getLogger(__name__)

# Cisco LDAP server configuration
LDAP_SERVER = "ds.cisco.com"
LDAP_PORT = 636  # LDAPS (SSL)
# Use the full Cisco domain as base, with filter to restrict to Employees OU
LDAP_BASE_DN = "dc=cisco,dc=com"
# Only search in Employees OU (exclude NIS maps and other entries)
LDAP_EMPLOYEE_FILTER = "(|(objectClass=user)(objectClass=person))"

# LDAP fields to search across
LDAP_SEARCH_FIELDS = [
    'cn', 'description', 'title', 'ciscoITDescription',
    'ciscoITType', 'manager', 'departmentNumber', 'mail'
]

# Attributes to retrieve
LDAP_ATTRIBUTES = [
    'cn', 'description', 'title', 'ciscoITDescription',
    'ciscoITType', 'manager', 'departmentNumber', 'mail',
    'telephoneNumber', 'mobile', 'l', 'co'
]


# Common question prefixes to strip from queries
QUERY_PREFIXES = [
    "who is", "who's", "what is", "what's",
    "tell me about", "find", "search for", "look up", "lookup",
    "info on", "information on", "information about", "details on", "details about",
    "get me", "show me", "can you find", "please find",
    "i need info on", "i need information on",
    "what do you know about", "what can you tell me about",
]

# Words to remove from the middle/end of queries
FILLER_WORDS = [
    "please", "thanks", "thank you", "cisco", "employee", "person", "user",
    "at cisco", "in cisco", "from cisco", "works at", "working at",
]


def _preprocess_query(query: str) -> str:
    """Extract the actual search term from a natural language query.
    
    Examples:
        "Who is Shubhang Tyagi" -> "Shubhang Tyagi"
        "Tell me about John Smith" -> "John Smith"
        "Find tdominic" -> "tdominic"
        "What's the org for CX Engineering" -> "CX Engineering"
    """
    processed = query.strip()
    
    # Convert to lowercase for matching but preserve original case
    lower = processed.lower()
    
    # Strip common question prefixes
    for prefix in QUERY_PREFIXES:
        if lower.startswith(prefix):
            processed = processed[len(prefix):].strip()
            lower = processed.lower()
            break
    
    # Remove filler words (case-insensitive)
    for filler in FILLER_WORDS:
        # Use word boundaries to avoid partial matches
        import re
        pattern = r'\b' + re.escape(filler) + r'\b'
        processed = re.sub(pattern, '', processed, flags=re.IGNORECASE)
    
    # Clean up extra whitespace
    processed = ' '.join(processed.split())
    
    # If query ends with "?" or "." strip it
    processed = processed.rstrip('?.')
    
    return processed.strip()


class CiscoDirectoryError(RuntimeError):
    """Raised when Cisco Directory LDAP query fails."""


@dataclass
class DirectoryChunk:
    """A chunk of retrieved content from Cisco Directory."""
    text: str
    source: str = "cisco-directory"
    score: float | None = None


class CiscoDirectoryClient:
    """Direct LDAP client for Cisco Directory queries.
    
    Uses ldap3 for direct access to ds.cisco.com LDAP server.
    """

    def __init__(
        self,
        ldap_user: str | None = None,
        ldap_password: str | None = None,
        max_results: int = 100,
        enabled: bool = True,
    ) -> None:
        self.ldap_user = ldap_user or os.environ.get("CISCO_LDAP_USER", "")
        self.ldap_password = ldap_password or os.environ.get("CISCO_LDAP_PASSWORD", "")
        self.max_results = max_results
        self.enabled = enabled and os.environ.get("CISCO_DIRECTORY_ENABLED", "true").lower() == "true"
        self._conn = None
        self._server = None

    @classmethod
    def from_env(cls) -> "CiscoDirectoryClient":
        """Create client from environment variables."""
        return cls(
            ldap_user=os.environ.get("CISCO_LDAP_USER", ""),
            ldap_password=os.environ.get("CISCO_LDAP_PASSWORD", ""),
            max_results=int(os.environ.get("CISCO_DIRECTORY_MAX_RESULTS", "100")),
            enabled=os.environ.get("CISCO_DIRECTORY_ENABLED", "true").lower() == "true",
        )

    def _ensure_connection(self):
        """Establish LDAP connection if not already connected."""
        if self._conn is None or not self._conn.bound:
            if not self.ldap_user or not self.ldap_password:
                raise CiscoDirectoryError(
                    "Missing CISCO_LDAP_USER or CISCO_LDAP_PASSWORD environment variables."
                )
            try:
                self._server = Server(
                    f"ldaps://{LDAP_SERVER}:{LDAP_PORT}",
                    use_ssl=True,
                    get_info=ALL
                )
                self._conn = Connection(
                    self._server,
                    user=self.ldap_user,
                    password=self.ldap_password,
                    auto_bind=True,
                    read_only=True
                )
                log.info("Connected to Cisco LDAP as %s", self.ldap_user)
            except Exception as e:
                log.error("Failed to connect to Cisco LDAP: %s", e)
                raise CiscoDirectoryError(f"Failed to connect to Cisco LDAP: {e}") from e

    def _get_attr(self, entry: Any, key: str) -> str:
        """Safely extract an attribute value from an LDAP entry."""
        try:
            val = getattr(entry, key, None)
            if val is None:
                return ""
            # ldap3 returns attribute values as list-like objects
            val_list = list(val) if hasattr(val, '__iter__') and not isinstance(val, str) else [val]
            return str(val_list[0]) if val_list else ""
        except Exception:
            return ""

    def _format_results(self, entries: list) -> str:
        """Format LDAP results into readable text for LLM consumption."""
        if not entries:
            return "No matching employees found in Cisco Directory."
        
        lines = [f"Found {len(entries)} matching employee(s) in Cisco Directory:\n"]
        
        for entry in entries:
            cn = self._get_attr(entry, "cn")
            name = self._get_attr(entry, "description")
            title = self._get_attr(entry, "title")
            org = self._get_attr(entry, "ciscoITDescription")
            email = self._get_attr(entry, "mail")
            manager_dn = self._get_attr(entry, "manager")
            location = self._get_attr(entry, "l")
            country = self._get_attr(entry, "co")
            phone = self._get_attr(entry, "telephoneNumber")
            
            # Extract manager CN from DN (e.g., "CN=jsmith,OU=..." -> "jsmith")
            manager = ""
            if manager_dn and "CN=" in manager_dn.upper():
                try:
                    manager = manager_dn.split(",")[0].split("=")[1]
                except (IndexError, ValueError):
                    manager = manager_dn
            
            # Build employee entry
            display_name = name if name else cn
            email_display = email if email else f"{cn}@cisco.com"
            
            lines.append(f"**{display_name}** ({email_display})")
            if title:
                lines.append(f"  - Title: {title}")
            if org:
                lines.append(f"  - Organization: {org}")
            if manager:
                lines.append(f"  - Reports to: {manager}")
            if location or country:
                loc_str = ", ".join(filter(None, [location, country]))
                lines.append(f"  - Location: {loc_str}")
            if phone:
                lines.append(f"  - Phone: {phone}")
            lines.append("")  # Empty line between entries
        
        return "\n".join(lines)

    async def search(self, query: str) -> list[DirectoryChunk]:
        """Query Cisco Directory LDAP for people/org information.
        
        Args:
            query: Search term (name, email prefix, org code, title, etc.)
            
        Returns:
            List containing a single DirectoryChunk with formatted results.
        """
        if not self.enabled:
            log.debug("Cisco Directory client is disabled")
            return []
        
        if not query.strip():
            return []
        
        # Preprocess query to extract actual search term from natural language
        search_term = _preprocess_query(query)
        log.info("Original query: %r -> Preprocessed: %r", query, search_term)
        
        if not search_term:
            log.warning("Query preprocessing resulted in empty search term")
            return []

        def _sync_search() -> list:
            # Create a fresh connection for each search to avoid SSL socket reuse issues
            # in concurrent async contexts
            if not self.ldap_user or not self.ldap_password:
                raise CiscoDirectoryError(
                    "Missing CISCO_LDAP_USER or CISCO_LDAP_PASSWORD environment variables."
                )
            
            server = Server(
                f"ldaps://{LDAP_SERVER}:{LDAP_PORT}",
                use_ssl=True,
                get_info=ALL,
                connect_timeout=10
            )
            conn = Connection(
                server,
                user=self.ldap_user,
                password=self.ldap_password,
                auto_bind=True,
                read_only=True,
                receive_timeout=30
            )
            log.info("Connected to Cisco LDAP as %s", self.ldap_user)
            
            try:
                # Escape special LDAP characters in query
                escaped_query = escape_filter_chars(search_term)
                
                # Build OR filter across key search fields
                # Use description for full name searches (cn is the username)
                filter_parts = [f"({field}=*{escaped_query}*)" for field in LDAP_SEARCH_FIELDS]
                field_filter = f"(|{''.join(filter_parts)})"
                
                # Combine with filter to only get employees with email (excludes NIS map entries)
                search_filter = f"(&{field_filter}(mail=*))"
                
                log.info("Searching LDAP with filter: %s", search_filter)
                
                # Execute search
                conn.search(
                    search_base=LDAP_BASE_DN,
                    search_filter=search_filter,
                    search_scope=SUBTREE,
                    attributes=LDAP_ATTRIBUTES,
                    size_limit=self.max_results
                )
                
                # Filter out non-employee entries (NIS maps, etc.)
                employee_entries = [
                    e for e in conn.entries 
                    if "OU=Employees" in str(e.entry_dn) or "OU=Cisco Users" in str(e.entry_dn)
                ]
                
                return employee_entries
            finally:
                # Always close the connection when done
                try:
                    conn.unbind()
                except Exception:
                    pass

        try:
            loop = asyncio.get_running_loop()
            entries = await loop.run_in_executor(None, _sync_search)
            
            log.info("LDAP search returned %d entries", len(entries))
            
            formatted = self._format_results(entries)
            return [DirectoryChunk(text=formatted, source="cisco-directory", score=1.0)]
            
        except CiscoDirectoryError:
            raise
        except Exception as e:
            log.error("Cisco Directory query failed: %s", e, exc_info=True)
            raise CiscoDirectoryError(f"Cisco Directory query failed: {e}") from e

    def close(self):
        """Close LDAP connection."""
        if self._conn:
            try:
                self._conn.unbind()
                log.info("Closed LDAP connection")
            except Exception as e:
                log.warning("Error closing LDAP connection: %s", e)
            finally:
                self._conn = None
                self._server = None


# Module-level singleton
_directory_client: CiscoDirectoryClient | None = None


def get_cisco_directory_client() -> CiscoDirectoryClient:
    """Get or create the Cisco Directory client singleton."""
    global _directory_client
    if _directory_client is None:
        _directory_client = CiscoDirectoryClient.from_env()
    return _directory_client

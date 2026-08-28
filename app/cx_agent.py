"""cx_agent.py — CX agent that synthesizes RAGaaS + Circuit Directory with Circuit LLM."""

from __future__ import annotations

import asyncio
import logging
import re
from collections import defaultdict
from dataclasses import dataclass, field
from typing import List, Any, Tuple, Dict

from cisco_directory_client import CiscoDirectoryError, get_cisco_directory_client
from llm import get_llm
from ragaas_client import RagaasClient, RagaasError
from relevancy_filter import check_relevancy, QueryCategory, IRRELEVANT_RESPONSE

log = logging.getLogger(__name__)

_SYSTEM_PROMPT = """You are a Cisco CX assistant. Synthesize a final answer using ONLY the retrieved context provided to you.

Rules:
1. Use both retrieval channels when available: RAGaaS and Cisco Directory.
2. If one source is missing or failed, continue with the available source and say what is missing.
3. Do not hallucinate facts that are not in the provided retrieval content.
4. Keep the response concise, accurate, and directly answer the user query.
5. Do NOT include any source citations, reference links, or footnotes in your answer.
6. The sources will be automatically appended as a footer after your response.
7. Focus on providing a clear, helpful answer to the user's question.
8. You have access to the conversation history. Use it to understand context and follow-up questions.
9. If the user refers to something mentioned earlier (like "he", "she", "they", "that person", "it"), use the conversation history to resolve what they mean.
"""

_SYNTHESIS_ERROR_MSG = "An error occurred while generating the final answer."

# Maximum number of conversation turns to keep in memory per session
_MAX_HISTORY_TURNS = 10


@dataclass
class SourceInfo:
    """Information about a source document."""
    title: str
    url: str
    source_type: str  # 'ragaas' or 'directory'


@dataclass
class ConversationTurn:
    """A single turn in the conversation."""
    user_query: str
    assistant_response: str
    sources: List[SourceInfo] = field(default_factory=list)


def _extract_chunk_text(content: object) -> str:
    """Handle streamed LLM content across provider formats."""
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        out: list[str] = []
        for item in content:
            if isinstance(item, str):
                out.append(item)
            elif isinstance(item, dict):
                text_value = item.get("text")
                if isinstance(text_value, str):
                    out.append(text_value)
        return "".join(out)

    return ""


def _extract_citations_from_text(text: str) -> Tuple[str, List[SourceInfo]]:
    """Extract markdown citations from RAGaaS answer text.
    
    RAGaaS returns text with inline citations like [1](url) and a reference section.
    This extracts them and returns clean text + source info.
    """
    sources: List[SourceInfo] = []
    seen_urls: set = set()
    
    # Pattern for inline markdown links: [text](url)
    link_pattern = r'\[([^\]]+)\]\(([^)]+)\)'
    
    # Find all markdown links
    for match in re.finditer(link_pattern, text):
        title = match.group(1).strip()
        url = match.group(2).strip()
        
        if url and url not in seen_urls:
            seen_urls.add(url)
            # Clean up title - remove leading numbers like "1. " or "[1] "
            clean_title = re.sub(r'^[\[\d\]\.]+\s*', '', title)
            if not clean_title:
                # Use filename from URL as title
                clean_title = url.split('/')[-1] if '/' in url else url
            
            sources.append(SourceInfo(
                title=clean_title,
                url=url,
                source_type="ragaas"
            ))
    
    # Also look for "Reference Document Links:" section
    ref_section_match = re.search(r'\*\*Reference Document Links?:\*\*\s*(.*?)$', text, re.DOTALL | re.IGNORECASE)
    if ref_section_match:
        ref_section = ref_section_match.group(1)
        for match in re.finditer(link_pattern, ref_section):
            title = match.group(1).strip()
            url = match.group(2).strip()
            if url and url not in seen_urls:
                seen_urls.add(url)
                sources.append(SourceInfo(
                    title=title if title else url.split('/')[-1],
                    url=url,
                    source_type="ragaas"
                ))
    
    return text, sources


def _convert_to_kb_url(original_url: str) -> str:
    """Convert RAGaaS internal URLs to local KB URLs.
    
    RAGaaS returns URLs like: https://local.cx-agent/kb/source/cx-eng-charter.md
    We convert them to: /kb/cx-eng-charter.md (relative URL for the KB endpoint)
    """
    if not original_url:
        return ""
    
    # Extract filename from various URL formats
    filename = ""
    
    # Pattern 1: https://local.cx-agent/kb/source/filename.md
    if "local.cx-agent/kb/source/" in original_url:
        filename = original_url.split("/kb/source/")[-1]
    # Pattern 2: Already a filename like "cx-eng-charter.md"
    elif original_url.endswith(".md") and "/" not in original_url:
        filename = original_url
    # Pattern 3: Any URL ending with .md
    elif original_url.endswith(".md"):
        filename = original_url.split("/")[-1]
    else:
        # Return original if we can't parse it
        return original_url
    
    # Return relative KB URL
    return f"/kb/{filename}"


def _format_citations(sources: List[SourceInfo]) -> str:
    """Format sources as italicized citations footer with clickable doc links."""
    if not sources:
        return ""
    
    lines = ["\n\n---", "*Sources:*"]
    seen = set()
    counter = 1
    
    for source in sources:
        # Deduplicate by title (URLs might vary but title is the key)
        if source.title in seen:
            continue
        seen.add(source.title)
        
        # Handle Cisco Directory separately - no link, just italic text
        if source.source_type == "directory" or source.title == "cisco-directory":
            lines.append(f"_{counter}. Cisco Directory_")
            counter += 1
            continue
        
        source_label = "RAGaaS KB"
        
        # Get the original filename for the docs link
        filename = source.title
        if not filename.endswith(".md"):
            filename = filename + ".md"
        
        # Make title more readable for display
        display_title = source.title
        if display_title.endswith(".md"):
            display_title = display_title[:-3]
        display_title = display_title.replace("-", " ").replace("_", " ").title()
        
        # Format as italicized clickable link to /kb-docs?file=filename
        docs_url = f"/kb-docs?file={filename}"
        lines.append(f"_{counter}. [{display_title}]({docs_url}) - {source_label}_")
        
        counter += 1
    
    return "\n".join(lines)


def _format_history_for_prompt(history: List[ConversationTurn]) -> str:
    """Format conversation history for inclusion in the prompt."""
    if not history:
        return ""
    
    lines = ["Previous conversation:"]
    for i, turn in enumerate(history, 1):
        lines.append(f"User: {turn.user_query}")
        # Strip citations from response for cleaner history
        response = turn.assistant_response
        if "\n\n---\n**Sources:**" in response:
            response = response.split("\n\n---\n**Sources:**")[0]
        lines.append(f"Assistant: {response}")
        lines.append("")  # Empty line between turns
    
    return "\n".join(lines)


class CXAgent:
    """Circuit-compatible streaming agent with dual retrieval + LLM synthesis."""

    SUPPORTED_CONTENT_TYPES = ["text", "text/plain"]

    def __init__(self, ragaas_client: RagaasClient | None = None, directory_client=None):
        self.ragaas_client = ragaas_client or RagaasClient.from_env()
        self.directory_client = directory_client or get_cisco_directory_client()
        # Session-based conversation history storage
        self._conversation_history: Dict[str, List[ConversationTurn]] = defaultdict(list)

    def get_history(self, session_id: str) -> List[ConversationTurn]:
        """Get conversation history for a session."""
        return self._conversation_history.get(session_id, [])

    def add_to_history(self, session_id: str, user_query: str, assistant_response: str, sources: List[SourceInfo] = None):
        """Add a turn to the conversation history."""
        turn = ConversationTurn(
            user_query=user_query,
            assistant_response=assistant_response,
            sources=sources or []
        )
        self._conversation_history[session_id].append(turn)
        
        # Trim history if it exceeds max turns
        if len(self._conversation_history[session_id]) > _MAX_HISTORY_TURNS:
            self._conversation_history[session_id] = self._conversation_history[session_id][-_MAX_HISTORY_TURNS:]
        
        log.info("Session %s now has %d turns in history", session_id, len(self._conversation_history[session_id]))

    def clear_history(self, session_id: str):
        """Clear conversation history for a session."""
        if session_id in self._conversation_history:
            del self._conversation_history[session_id]
            log.info("Cleared history for session %s", session_id)

    async def _retrieve_ragaas(self, query: str) -> tuple[str, str, List[SourceInfo]]:
        """Retrieve from RAGaaS and extract sources from answer text."""
        try:
            rag_result = await self.ragaas_client.query(query)
            rag_answer = rag_result.answer.strip() or "[RAGaaS returned an empty answer]"
            
            # Extract citations embedded in the answer text
            _, sources = _extract_citations_from_text(rag_answer)
            
            # Also check raw response for reference_urls
            raw_data = rag_result.raw
            if isinstance(raw_data, dict):
                ref_urls = raw_data.get("reference_urls", [])
                if isinstance(ref_urls, list):
                    for url in ref_urls:
                        if isinstance(url, str) and url.strip():
                            sources.append(SourceInfo(
                                title=url.split('/')[-1] if '/' in url else url,
                                url=url,
                                source_type="ragaas"
                            ))
            
            rag_sources_str = ", ".join([s.title for s in sources]) if sources else "embedded in answer"
            return rag_answer, rag_sources_str, sources
            
        except RagaasError as exc:
            log.warning("RAGaaS query failed: %s", exc)
            return f"[RAGaaS retrieval failed: {exc}]", "unavailable", []
        except Exception as exc:
            log.warning("Unexpected RAGaaS error: %s", exc, exc_info=True)
            return f"[RAGaaS retrieval failed: {exc}]", "unavailable", []

    async def _retrieve_cisco_directory(self, query: str) -> tuple[str, List[SourceInfo]]:
        """Retrieve from Circuit Directory and extract sources."""
        try:
            chunks = await self.directory_client.search(query)
            if not chunks:
                return "[Cisco Directory returned no results]", []

            parts: List[str] = []
            sources: List[SourceInfo] = []
            seen_sources: set = set()
            
            for chunk in chunks:
                if chunk.text and chunk.text.strip():
                    parts.append(chunk.text.strip())
                    
                    # Extract source info from chunk
                    source_name = getattr(chunk, 'source', None) or "Cisco Directory"
                    
                    if source_name not in seen_sources:
                        seen_sources.add(source_name)
                        sources.append(SourceInfo(
                            title=source_name,
                            url="",  # Circuit chunks don't have URLs
                            source_type="directory"
                        ))
            
            if not parts:
                return "[Cisco Directory returned no textual results]", []
                
            return "\n\n".join(parts), sources
            
        except CiscoDirectoryError as exc:
            log.warning("Circuit Directory query failed: %s", exc)
            return f"[Cisco Directory retrieval failed: {exc}]", []
        except Exception as exc:
            log.warning("Unexpected Circuit Directory error: %s", exc, exc_info=True)
            return f"[Cisco Directory retrieval failed: {exc}]", []

    async def stream(self, query: str, session_id: str):
        """Yield chunks compatible with the Circuit A2A TaskUpdater protocol.

        Executes dual retrieval (RAGaaS + Cisco Directory), then uses
        Circuit LLM to synthesize the final response with citations.

        Args:
            query: The user's question.
            session_id: The session ID for conversation history tracking.

        Yields:
            Dict chunks with is_task_complete, require_user_input, and content keys.
        """
        if not query.strip():
            yield {
                "is_task_complete": True,
                "require_user_input": False,
                "content": "No query provided.",
            }
            return

        # === RELEVANCY CHECK ===
        # Filter out irrelevant queries before wasting resources on retrieval
        try:
            llm = get_llm()
            relevancy_result = await check_relevancy(query, llm)
            log.info("Relevancy check: query=%r, relevant=%s, category=%s, reason=%s",
                     query, relevancy_result.is_relevant, relevancy_result.category.value, relevancy_result.reason)
            
            if not relevancy_result.is_relevant:
                log.info("Rejecting irrelevant query: %r", query)
                yield {
                    "is_task_complete": True,
                    "require_user_input": False,
                    "content": IRRELEVANT_RESPONSE,
                }
                return
        except Exception as e:
            log.warning("Relevancy check failed, proceeding with query: %s", e)
            # Continue processing if relevancy check fails

        # Get conversation history for this session
        history = self.get_history(session_id)
        history_text = _format_history_for_prompt(history)
        
        log.info("Processing query for session %s with %d history turns", session_id, len(history))

        # Execute dual retrieval
        rag_task = asyncio.create_task(self._retrieve_ragaas(query))
        directory_task = asyncio.create_task(self._retrieve_cisco_directory(query))
        
        rag_answer, rag_sources_str, rag_source_infos = await rag_task
        directory_answer, directory_source_infos = await directory_task
        
        # Combine all sources (deduplicated)
        all_sources: List[SourceInfo] = []
        seen_titles: set = set()
        
        for src in rag_source_infos + directory_source_infos:
            if src.title not in seen_titles:
                seen_titles.add(src.title)
                all_sources.append(src)
        
        log.info("Retrieved %d sources: %s", len(all_sources), [s.title for s in all_sources])

        # Build the synthesis prompt with history
        synthesis_prompt_parts = []
        
        if history_text:
            synthesis_prompt_parts.append(history_text)
            synthesis_prompt_parts.append("")  # Empty line
        
        synthesis_prompt_parts.extend([
            "Current user query:",
            query,
            "",
            "RAGaaS answer:",
            rag_answer,
            "",
            "RAGaaS sources:",
            rag_sources_str,
            "",
            "Cisco Directory answer:",
            directory_answer,
            "",
            "Task:",
            "Synthesize a single final response to the user using the provided inputs. "
            "Use the conversation history to understand context and resolve any references to previous topics. "
            "Do NOT include any source citations, reference links, or footnotes - they will be added automatically as a footer."
        ])
        
        synthesis_prompt = "\n".join(synthesis_prompt_parts)

        from langchain_core.messages import AIMessageChunk, HumanMessage, SystemMessage

        try:
            llm = get_llm()
            messages = [
                SystemMessage(content=_SYSTEM_PROMPT),
                HumanMessage(content=synthesis_prompt),
            ]

            emitted_any = False
            full_response = ""
            
            async for chunk in llm.astream(messages):
                text = ""
                if isinstance(chunk, AIMessageChunk):
                    text = _extract_chunk_text(chunk.content)
                elif hasattr(chunk, "content"):
                    text = _extract_chunk_text(getattr(chunk, "content"))

                if not text:
                    continue

                emitted_any = True
                full_response += text
                yield {
                    "is_task_complete": False,
                    "require_user_input": False,
                    "content": text,
                }

            # ALWAYS append citations footer if we have sources
            citations = ""
            if all_sources:
                citations = _format_citations(all_sources)
                log.info("Appending citations footer with %d sources", len(all_sources))
                full_response += citations
                yield {
                    "is_task_complete": False,
                    "require_user_input": False,
                    "content": citations,
                }
            else:
                log.warning("No sources found to append as citations")

            if not emitted_any:
                full_response = "I could not generate a synthesized response from the retrieved context."
                yield {
                    "is_task_complete": False,
                    "require_user_input": False,
                    "content": full_response,
                }

            # Store this turn in conversation history
            self.add_to_history(session_id, query, full_response, all_sources)

            yield {"is_task_complete": True, "require_user_input": False, "content": ""}

        except Exception as exc:
            log.error("CXAgent synthesis error: %s", exc, exc_info=True)
            yield {
                "is_task_complete": True,
                "require_user_input": False,
                "content": _SYNTHESIS_ERROR_MSG,
            }

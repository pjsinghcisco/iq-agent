"""
cx_agent_executor.py — A2A AgentExecutor for the CX Knowledge Base Agent

Bridges the Circuit A2A runtime (RequestContext / EventQueue / TaskUpdater)
with the CXAgent streaming interface.
"""

from __future__ import annotations

import logging

from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.server.tasks import TaskUpdater
from a2a.types import (
    InternalError,
    InvalidParamsError,
    Part,
    Task,
    TaskState,
    TextPart,
    UnsupportedOperationError,
)
from a2a.utils import new_agent_text_message, new_task
from a2a.utils.errors import ServerError

from cx_agent import CXAgent

log = logging.getLogger(__name__)


class CXAgentExecutor(AgentExecutor):
    """A2A executor that drives CXAgent and forwards streaming chunks to the event queue."""

    def __init__(self):
        self.agent = CXAgent()

    # ------------------------------------------------------------------
    # Execute
    # ------------------------------------------------------------------

    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        log.info("CXAgentExecutor.execute called")

        if not isinstance(self.agent, CXAgent):
            raise UnsupportedOperationError("This executor only supports CXAgent.")

        # Extract the user's query from the A2A message
        query = context.get_user_input("query") or ""
        if not query:
            # Fallback: pull text from the first text part of the message
            try:
                for part in context.message.parts:
                    if hasattr(part, "root") and hasattr(part.root, "text"):
                        query = part.root.text
                        break
            except Exception:
                pass

        if not query:
            raise InvalidParamsError("No query text found in the request message.")

        # Create or retrieve the task
        task = context.current_task
        if not task:
            task = new_task(context.message)
            await event_queue.enqueue_event(task)

        session_id = task.context_id
        updater = TaskUpdater(event_queue, task.id, task.context_id)

        # Accumulate the final answer text for the artifact
        final_content_parts: list[str] = []

        try:
            async for chunk in self.agent.stream(query, session_id):
                if not chunk["is_task_complete"]:
                    # Stream intermediate tokens back to the caller in real time
                    if chunk["content"]:
                        await updater.update_status(
                            TaskState.working,
                            new_agent_text_message(
                                chunk["content"],
                                task.context_id,
                                task.id,
                            ),
                        )
                        final_content_parts.append(chunk["content"])
                else:
                    # Some agents emit answer text only in the completion chunk.
                    if chunk.get("content"):
                        final_content_parts.append(chunk["content"])

                    # Task is complete — emit the full answer as an artifact
                    full_answer = "".join(final_content_parts)
                    if not full_answer.strip():
                        full_answer = "No answer was generated for this request."
                    await updater.add_artifact(
                        [Part(root=TextPart(text=full_answer))],
                        name="CX Knowledge Base Answer",
                    )
                    await updater.complete()
                    break

        except Exception as exc:
            log.error("CXAgentExecutor execution error: %s", exc, exc_info=True)
            try:
                await updater.update_status(
                    TaskState.failed,
                    new_agent_text_message(
                        "An error occurred while processing your request.",
                        task.context_id,
                        task.id,
                    ),
                )
            except Exception:
                pass
            raise ServerError(error=InternalError()) from exc

    # ------------------------------------------------------------------
    # Cancel
    # ------------------------------------------------------------------

    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> Task:
        task = context.current_task
        if task:
            updater = TaskUpdater(event_queue, task.id, task.context_id)
            await updater.update_status(
                TaskState.cancelled,
                new_agent_text_message(
                    "Task has been cancelled.",
                    task.context_id,
                    task.id,
                ),
            )
            return task
        raise InvalidParamsError("No current task to cancel.")

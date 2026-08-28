"""
chainlit_app.py — Chainlit UI for Cisco CX Skill Bot

Provides a modern chat interface with streaming responses, citations,
and conversation memory.
"""

import os
import sys
from typing import List

# Add app directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "app"))

import chainlit as cl
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize SQLite data layer for chat persistence
from data_layer import SQLiteDataLayer

@cl.data_layer
def get_data_layer():
    return SQLiteDataLayer(db_path="/opt/cx-agent/.chainlit/data.db")

from cx_agent import CXAgent

# Initialize the agent (single instance to maintain conversation history)
agent = CXAgent()


@cl.set_starters
async def set_starters():
    """Set starter questions for new conversations."""
    return [
        cl.Starter(
            label="CX Leadership",
            message="Who leads CX Engineering?",
            icon="/public/icons/people.svg",
        ),
        cl.Starter(
            label="Acronyms",
            message="What does AVF stand for?",
            icon="/public/icons/info.svg",
        ),
        cl.Starter(
            label="Cisco IQ Platform",
            message="Give me an overview of the Cisco IQ platform",
            icon="/public/icons/platform.svg",
        ),
        cl.Starter(
            label="CX Services",
            message="What is the CX service portfolio?",
            icon="/public/icons/services.svg",
        ),
    ]


@cl.on_chat_start
async def on_chat_start():
    """Initialize the chat session."""
    session_id = cl.user_session.get("id")
    cl.user_session.set("session_id", session_id)
    
    # Clear any existing agent history for this session (fresh start)
    agent.clear_history(session_id)


@cl.on_message
async def on_message(message: cl.Message):
    """Handle incoming messages with streaming, citations, and conversation memory."""
    query = message.content.strip()
    
    if not query:
        await cl.Message(content="Please enter a question.").send()
        return
    
    # Check for special commands
    if query.lower() in ["/clear", "/reset", "/new"]:
        session_id = cl.user_session.get("session_id")
        agent.clear_history(session_id)
        await cl.Message(content="Conversation history cleared.").send()
        return
    
    if query.lower() in ["/help", "/?", "/h"]:
        await cl.Message(
            content="**Commands:**\n"
                    "- `/clear` - Clear conversation history\n"
                    "- `/help` - Show this help\n\n"
                    "**Tips:**\n"
                    "- Ask follow-up questions - I remember our conversation\n"
                    "- Click source links to view KB documents"
        ).send()
        return
    
    session_id = cl.user_session.get("session_id", "default")
    
    # Create message for streaming response
    msg = cl.Message(content="")
    await msg.send()
    
    try:
        async for chunk in agent.stream(query, session_id):
            content = chunk.get("content", "")
            if content:
                await msg.stream_token(content)
            
            if chunk.get("is_task_complete"):
                break
        
        # Finalize the message
        await msg.update()
        
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        error_msg = f"An error occurred:\n```\n{str(e)}\n```"
        await msg.stream_token(error_msg)
        await msg.update()
        print(f"Error: {error_details}")


@cl.on_chat_end
async def on_chat_end():
    """Clean up when chat ends."""
    pass


@cl.on_stop
async def on_stop():
    """Handle stop events."""
    pass


if __name__ == "__main__":
    from chainlit.cli import run_chainlit
    run_chainlit(__file__)

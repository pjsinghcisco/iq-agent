"""
SQLite Data Layer for Chainlit Chat Persistence
"""

import json
import os
import sqlite3
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from chainlit.data import BaseDataLayer, queue_until_user_message
from chainlit.element import ElementDict
from chainlit.step import StepDict
from chainlit.types import (
    Feedback,
    PageInfo,
    PaginatedResponse,
    Pagination,
    ThreadDict,
    ThreadFilter,
)
from chainlit.user import PersistedUser, User


class SQLiteDataLayer(BaseDataLayer):
    
    def __init__(self, db_path: str = ".chainlit/data.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self._init_db()
    
    def _get_conn(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def _init_db(self):
        conn = self._get_conn()
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id TEXT PRIMARY KEY,
                identifier TEXT UNIQUE NOT NULL,
                metadata TEXT,
                created_at TEXT NOT NULL
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS threads (
                id TEXT PRIMARY KEY,
                name TEXT,
                user_id TEXT,
                metadata TEXT,
                tags TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS steps (
                id TEXT PRIMARY KEY,
                thread_id TEXT NOT NULL,
                parent_id TEXT,
                name TEXT,
                type TEXT,
                input TEXT,
                output TEXT,
                metadata TEXT,
                start_time TEXT,
                end_time TEXT,
                created_at TEXT NOT NULL
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS elements (
                id TEXT PRIMARY KEY,
                thread_id TEXT,
                step_id TEXT,
                type TEXT,
                name TEXT,
                url TEXT,
                content TEXT,
                mime TEXT,
                metadata TEXT,
                created_at TEXT NOT NULL
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS feedback (
                id TEXT PRIMARY KEY,
                step_id TEXT,
                value INTEGER,
                comment TEXT,
                created_at TEXT NOT NULL
            )
        """)
        
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_threads_user ON threads(user_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_threads_updated ON threads(updated_at DESC)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_steps_thread ON steps(thread_id)")
        
        conn.commit()
        conn.close()
    
    def _now(self) -> str:
        return datetime.now(timezone.utc).isoformat()
    
    async def get_user(self, identifier: str) -> Optional[PersistedUser]:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE identifier = ?", (identifier,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return PersistedUser(
                id=row["id"],
                identifier=row["identifier"],
                metadata=json.loads(row["metadata"] or "{}"),
                createdAt=row["created_at"],
            )
        return None
    
    async def create_user(self, user: User) -> Optional[PersistedUser]:
        existing = await self.get_user(user.identifier)
        if existing:
            return existing
        
        conn = self._get_conn()
        cursor = conn.cursor()
        user_id = str(uuid.uuid4())
        now = self._now()
        
        cursor.execute(
            "INSERT INTO users (id, identifier, metadata, created_at) VALUES (?, ?, ?, ?)",
            (user_id, user.identifier, json.dumps(user.metadata or {}), now)
        )
        conn.commit()
        conn.close()
        
        return PersistedUser(
            id=user_id,
            identifier=user.identifier,
            metadata=user.metadata or {},
            createdAt=now,
        )
    
    async def delete_feedback(self, feedback_id: str) -> bool:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM feedback WHERE id = ?", (feedback_id,))
        deleted = cursor.rowcount > 0
        conn.commit()
        conn.close()
        return deleted
    
    async def upsert_feedback(self, feedback: Feedback) -> str:
        conn = self._get_conn()
        cursor = conn.cursor()
        feedback_id = feedback.id or str(uuid.uuid4())
        
        cursor.execute(
            "INSERT OR REPLACE INTO feedback (id, step_id, value, comment, created_at) VALUES (?, ?, ?, ?, ?)",
            (feedback_id, feedback.forId, feedback.value, feedback.comment, self._now())
        )
        conn.commit()
        conn.close()
        return feedback_id
    
    @queue_until_user_message()
    async def create_element(self, element: "ElementDict"):
        conn = self._get_conn()
        cursor = conn.cursor()
        
        cursor.execute(
            "INSERT OR REPLACE INTO elements (id, thread_id, step_id, type, name, url, content, mime, metadata, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                element.get("id", str(uuid.uuid4())),
                element.get("threadId"),
                element.get("forId"),
                element.get("type"),
                element.get("name"),
                element.get("url"),
                element.get("content"),
                element.get("mime"),
                json.dumps(element.get("metadata", {})),
                self._now()
            )
        )
        conn.commit()
        conn.close()
    
    async def get_element(self, thread_id: str, element_id: str) -> Optional[ElementDict]:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM elements WHERE id = ? AND thread_id = ?", (element_id, thread_id))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return ElementDict(
                id=row["id"],
                threadId=row["thread_id"],
                forId=row["step_id"],
                type=row["type"],
                name=row["name"],
                url=row["url"],
                content=row["content"],
                mime=row["mime"],
                metadata=json.loads(row["metadata"] or "{}"),
            )
        return None
    
    @queue_until_user_message()
    async def delete_element(self, element_id: str, thread_id: Optional[str] = None):
        conn = self._get_conn()
        cursor = conn.cursor()
        if thread_id:
            cursor.execute("DELETE FROM elements WHERE id = ? AND thread_id = ?", (element_id, thread_id))
        else:
            cursor.execute("DELETE FROM elements WHERE id = ?", (element_id,))
        conn.commit()
        conn.close()
    
    @queue_until_user_message()
    async def create_step(self, step_dict: StepDict):
        conn = self._get_conn()
        cursor = conn.cursor()
        
        thread_id = step_dict.get("threadId")
        if thread_id:
            cursor.execute("UPDATE threads SET updated_at = ? WHERE id = ?", (self._now(), thread_id))
        
        cursor.execute(
            "INSERT OR REPLACE INTO steps (id, thread_id, parent_id, name, type, input, output, metadata, start_time, end_time, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                step_dict.get("id", str(uuid.uuid4())),
                thread_id,
                step_dict.get("parentId"),
                step_dict.get("name"),
                step_dict.get("type"),
                step_dict.get("input"),
                step_dict.get("output"),
                json.dumps(step_dict.get("metadata", {})),
                step_dict.get("startTime"),
                step_dict.get("endTime"),
                self._now()
            )
        )
        conn.commit()
        conn.close()
    
    @queue_until_user_message()
    async def update_step(self, step_dict: StepDict):
        await self.create_step(step_dict)
    
    @queue_until_user_message()
    async def delete_step(self, step_id: str):
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM steps WHERE id = ?", (step_id,))
        conn.commit()
        conn.close()
    
    async def get_thread_author(self, thread_id: str) -> str:
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT user_id FROM threads WHERE id = ?", (thread_id,))
        row = cursor.fetchone()
        conn.close()
        return row["user_id"] if row and row["user_id"] else ""
    
    async def delete_thread(self, thread_id: str):
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM steps WHERE thread_id = ?", (thread_id,))
        cursor.execute("DELETE FROM elements WHERE thread_id = ?", (thread_id,))
        cursor.execute("DELETE FROM threads WHERE id = ?", (thread_id,))
        conn.commit()
        conn.close()
    
    async def list_threads(self, pagination: Pagination, filters: ThreadFilter) -> PaginatedResponse[ThreadDict]:
        conn = self._get_conn()
        cursor = conn.cursor()
        
        query = "SELECT * FROM threads WHERE 1=1"
        params = []
        
        if filters.userId:
            query += " AND user_id = ?"
            params.append(filters.userId)
        
        if filters.search:
            query += " AND name LIKE ?"
            params.append(f"%{filters.search}%")
        
        query += " ORDER BY updated_at DESC"
        
        limit = pagination.first or 20
        query += f" LIMIT {limit + 1}"
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        
        has_next = len(rows) > limit
        if has_next:
            rows = rows[:limit]
        
        threads = []
        for row in rows:
            cursor.execute("SELECT * FROM steps WHERE thread_id = ? ORDER BY created_at ASC", (row["id"],))
            step_rows = cursor.fetchall()
            
            steps = [
                StepDict(
                    id=s["id"],
                    threadId=s["thread_id"],
                    parentId=s["parent_id"],
                    name=s["name"],
                    type=s["type"],
                    input=s["input"],
                    output=s["output"],
                    metadata=json.loads(s["metadata"] or "{}"),
                    startTime=s["start_time"],
                    endTime=s["end_time"],
                    createdAt=s["created_at"],
                )
                for s in step_rows
            ]
            
            threads.append(
                ThreadDict(
                    id=row["id"],
                    name=row["name"],
                    userId=row["user_id"],
                    metadata=json.loads(row["metadata"] or "{}"),
                    tags=json.loads(row["tags"] or "[]"),
                    createdAt=row["created_at"],
                    steps=steps,
                )
            )
        
        conn.close()
        
        return PaginatedResponse(
            data=threads,
            pageInfo=PageInfo(
                hasNextPage=has_next,
                endCursor=threads[-1]["id"] if threads else None,
            ),
        )
    
    async def get_thread(self, thread_id: str) -> Optional[ThreadDict]:
        conn = self._get_conn()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM threads WHERE id = ?", (thread_id,))
        row = cursor.fetchone()
        
        if not row:
            conn.close()
            return None
        
        cursor.execute("SELECT * FROM steps WHERE thread_id = ? ORDER BY created_at ASC", (thread_id,))
        step_rows = cursor.fetchall()
        
        steps = [
            StepDict(
                id=s["id"],
                threadId=s["thread_id"],
                parentId=s["parent_id"],
                name=s["name"],
                type=s["type"],
                input=s["input"],
                output=s["output"],
                metadata=json.loads(s["metadata"] or "{}"),
                startTime=s["start_time"],
                endTime=s["end_time"],
                createdAt=s["created_at"],
            )
            for s in step_rows
        ]
        
        cursor.execute("SELECT * FROM elements WHERE thread_id = ?", (thread_id,))
        element_rows = cursor.fetchall()
        
        elements = [
            ElementDict(
                id=e["id"],
                threadId=e["thread_id"],
                forId=e["step_id"],
                type=e["type"],
                name=e["name"],
                url=e["url"],
                content=e["content"],
                mime=e["mime"],
                metadata=json.loads(e["metadata"] or "{}"),
            )
            for e in element_rows
        ]
        
        conn.close()
        
        return ThreadDict(
            id=row["id"],
            name=row["name"],
            userId=row["user_id"],
            metadata=json.loads(row["metadata"] or "{}"),
            tags=json.loads(row["tags"] or "[]"),
            createdAt=row["created_at"],
            steps=steps,
            elements=elements,
        )
    
    async def update_thread(
        self,
        thread_id: str,
        name: Optional[str] = None,
        user_id: Optional[str] = None,
        metadata: Optional[Dict] = None,
        tags: Optional[List[str]] = None,
    ):
        conn = self._get_conn()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM threads WHERE id = ?", (thread_id,))
        existing = cursor.fetchone()
        
        if not existing:
            cursor.execute(
                "INSERT INTO threads (id, name, user_id, metadata, tags, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (thread_id, name or "New Chat", user_id, json.dumps(metadata or {}), json.dumps(tags or []), self._now(), self._now())
            )
        else:
            updates = ["updated_at = ?"]
            params = [self._now()]
            
            if name is not None:
                updates.append("name = ?")
                params.append(name)
            if user_id is not None:
                updates.append("user_id = ?")
                params.append(user_id)
            if metadata is not None:
                updates.append("metadata = ?")
                params.append(json.dumps(metadata))
            if tags is not None:
                updates.append("tags = ?")
                params.append(json.dumps(tags))
            
            params.append(thread_id)
            cursor.execute(f"UPDATE threads SET {', '.join(updates)} WHERE id = ?", params)
        
        conn.commit()
        conn.close()
    
    async def build_debug_url(self) -> str:
        return ""
    
    async def close(self) -> None:
        pass
    
    async def get_favorite_steps(self, user_id: str) -> List[StepDict]:
        return []

from pydantic import BaseModel


class CXQueryRequest(BaseModel):
    """Schema for an incoming CX knowledge-base query."""
    query: str

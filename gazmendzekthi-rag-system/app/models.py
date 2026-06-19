from pydantic import BaseModel, Field
from typing import List, Optional

class QueryRequest(BaseModel):
    question: str = Field(..., min_length=3, examples=["Which selected team has the most Champions League titles?"])
    top_k: int = Field(5, ge=1, le=10)

class Source(BaseModel):
    document_id: str
    file: str
    club: str
    score: Optional[float] = None
    text_preview: str

class QueryResponse(BaseModel):
    answer: str
    sources: List[Source]
    used_context: str

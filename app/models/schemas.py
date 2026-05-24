from pydantic import BaseModel, Field
from typing import Optional

class ChatRequest(BaseModel):
    message: str
    sessionId: Optional[str] = Field(default="default_session")

class ChatResponse(BaseModel):
    reply: str
    tokensUsed: Optional[int] = Field(default=0)
    retrievedChunks: Optional[int] = Field(default=0)

class HealthResponse(BaseModel):
    status: str
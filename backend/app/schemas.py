from pydantic import BaseModel
from typing import Optional

class ChatRequest(BaseModel):
    session_id: str = "default"
    message: str
    platform: Optional[str] = "All"
    state: Optional[str] = "All"

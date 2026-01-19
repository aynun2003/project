from pydantic import BaseModel
from typing import Optional

class ChatRequest(BaseModel):
    message: str
    file_text: Optional[str] = None
    has_image: bool = False

class ChatResponse(BaseModel):
    reply: str

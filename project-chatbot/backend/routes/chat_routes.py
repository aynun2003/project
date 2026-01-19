from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from schemas.chat_schema import ChatRequest, ChatResponse
from services.chat_service import chat_with_memory

router = APIRouter(prefix="/chat")

@router.post("/", response_model=ChatResponse)
def chat(payload: ChatRequest, db: Session = Depends(get_db)):
    reply = chat_with_memory(
        db,
        payload.message,
        payload.file_text,
        payload.has_image
    )
    return {"reply": reply}

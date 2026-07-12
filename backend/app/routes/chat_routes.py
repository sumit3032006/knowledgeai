
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from knowledgeai.backend.app.database import get_db
from knowledgeai.backend.app.core.dependencies import get_current_user
from knowledgeai.backend.app.schemas.chat_schema import ChatSession as ChatSessionSchema, ChatMessage as ChatMessageSchema
from knowledgeai.backend.app.controllers.chat_controller import ChatController
from knowledgeai.backend.app.models.user import User

router = APIRouter(prefix="/api/chat", tags=["chat"])
chat_controller = ChatController()

@router.post("/sessions", response_model=ChatSessionSchema)
async def create_session(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return await chat_controller.create_session(current_user.id, db)

@router.get("/sessions", response_model=List[ChatSessionSchema])
async def get_sessions(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return await chat_controller.get_sessions(current_user.id, db)

@router.post("/sessions/{session_id}/messages")
async def send_message(
    session_id: int, 
    message: str, 
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    return await chat_controller.chat(current_user.id, session_id, message, db)


from sqlalchemy.orm import Session
from knowledgeai.backend.app.models.chat import ChatSession, ChatMessage
from knowledgeai.backend.app.services.rag_service import RAGService
import json

class ChatController:
    def __init__(self):
        self.rag_service = RAGService()

    async def create_session(self, user_id: int, db: Session):
        session = ChatSession(user_id=user_id)
        db.add(session)
        db.commit()
        db.refresh(session)
        return session

    async def get_sessions(self, user_id: int, db: Session):
        return db.query(ChatSession).filter(ChatSession.user_id == user_id).order_by(ChatSession.updated_at.desc()).all()

    async def chat(self, user_id: int, session_id: int, message: str, db: Session):
        # 1. Save user message
        user_msg = ChatMessage(session_id=session_id, role="user", content=message)
        db.add(user_msg)
        
        # 2. Get AI response via RAG
        rag_result = await self.rag_service.get_answer(user_id, message)
        
        # 3. Save assistant message
        assistant_msg = ChatMessage(
            session_id=session_id, 
            role="assistant", 
            content=rag_result["answer"],
            sources=json.dumps(rag_result["sources"])
        )
        db.add(assistant_msg)
        
        # 4. Update session timestamp
        session = db.query(ChatSession).filter(ChatSession.id == session_id).first()
        session.updated_at = func.now()
        
        db.commit()
        return rag_result

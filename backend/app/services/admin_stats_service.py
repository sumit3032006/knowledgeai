
from sqlalchemy.orm import Session
from knowledgeai.backend.app.models.user import User
from knowledgeai.backend.app.models.document import Document
from sqlalchemy import func

class AdminStatsService:
    @staticmethod
    def get_global_stats(db: Session):
        total_users = db.query(User).count()
        total_docs = db.query(Document).count()
        total_storage = db.query(func.sum(Document.size)).scalar() or 0
        
        return {
            "total_users": total_users,
            "total_documents": total_docs,
            "total_storage_bytes": total_storage,
            "ai_requests_count": 0 # Placeholder for logs count
        }

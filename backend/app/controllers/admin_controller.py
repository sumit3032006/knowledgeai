
from sqlalchemy.orm import Session
from knowledgeai.backend.app.services.admin_stats_service import AdminStatsService
from fastapi import HTTPException

class AdminController:
    @staticmethod
    async def get_dashboard_stats(db: Session, current_user):
        # In a real app, check if current_user.is_admin
        if not current_user.email.endswith('@admin.com'): # Simple check for demo
            raise HTTPException(status_code=403, detail="Not authorized")
        return AdminStatsService.get_global_stats(db)

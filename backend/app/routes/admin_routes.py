
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from knowledgeai.backend.app.database import get_db
from knowledgeai.backend.app.core.dependencies import get_current_user
from knowledgeai.backend.app.controllers.admin_controller import AdminController

router = APIRouter(prefix="/api/admin", tags=["admin"])

@router.get("/stats")
async def get_stats(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return await AdminController.get_dashboard_stats(db, current_user)

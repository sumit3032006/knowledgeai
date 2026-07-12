
from fastapi import APIRouter, Depends, UploadFile, File, Optional
from sqlalchemy.orm import Session
from typing import List
from knowledgeai.backend.app.database import get_db
from knowledgeai.backend.app.core.dependencies import get_current_user
from knowledgeai.backend.app.schemas.document_schema import Document as DocumentSchema
from knowledgeai.backend.app.controllers.document_controller import DocumentController
from knowledgeai.backend.app.models.user import User

router = APIRouter(prefix="/api/documents", tags=["documents"])

@router.post("/upload", response_model=DocumentSchema)
async def upload_document(
    file: UploadFile = File(...),
    folder_id: Optional[int] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return await DocumentController.upload_document(file, current_user.id, db, folder_id)

@router.get("/", response_model=List[DocumentSchema])
async def get_documents(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return await DocumentController.get_user_documents(current_user.id, db)

@router.delete("/{doc_id}")
async def delete_document(
    doc_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return await DocumentController.delete_document(doc_id, current_user.id, db)


from fastapi import UploadFile, HTTPException, status
from sqlalchemy.orm import Session
from knowledgeai.backend.app.models.document import Document
from knowledgeai.backend.app.services.file_service import FileService
from knowledgeai.backend.app.services.extraction.extractor_factory import ExtractorFactory
from knowledgeai.backend.app.services.chunking_service import ChunkingService
from knowledgeai.backend.app.services.vector_store_service import VectorStoreService

class DocumentController:
    @staticmethod
    async def upload_document(file: UploadFile, user_id: int, db: Session, folder_id: int = None):
        # Check storage limit (5GB = 5 * 1024 * 1024 * 1024 bytes)
        MAX_STORAGE = 5 * 1024 * 1024 * 1024
        from sqlalchemy import func
        current_usage = db.query(func.sum(Document.size)).filter(Document.user_id == user_id).scalar() or 0
        
        if current_usage >= MAX_STORAGE:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Storage limit reached (5GB max)"
            )

        file_path = FileService.save_file(file, user_id)
        file_size = FileService.get_file_size(file_path)
        
        if current_usage + file_size > MAX_STORAGE:
            FileService.delete_file(file_path)
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="File exceeds remaining storage quota"
            )

        db_document = Document(
            user_id=user_id,
            folder_id=folder_id,
            filename=file.filename,
            storage_path=file_path,
            size=file_size,
            status="completed"
        )
        db.add(db_document)
        db.commit()
        db.refresh(db_document)

        # Trigger automated analysis (Extraction -> Chunking -> Vector Store)
        try:
            extractor = ExtractorFactory.get_extractor(file.filename)
            if extractor:
                text = extractor.extract_text(file_path)
                chunks = ChunkingService.chunk_text(text)
                
                vector_store = VectorStoreService()
                ids = [f"{db_document.id}_{i}" for i in range(len(chunks))]
                metadatas = [{"filename": file.filename, "doc_id": db_document.id} for _ in chunks]
                
                vector_store.add_documents(user_id, chunks, ids, metadatas)
                
                db_document.extracted_text_status = "completed"
                db.commit()
        except Exception as e:
            print(f"Automated analysis failed: {e}")
            db_document.extracted_text_status = "failed"
            db.commit()

        return db_document

    @staticmethod
    async def get_user_documents(user_id: int, db: Session):
        return db.query(Document).filter(Document.user_id == user_id).all()

    @staticmethod
    async def delete_document(doc_id: int, user_id: int, db: Session):
        doc = db.query(Document).filter(Document.id == doc_id, Document.user_id == user_id).first()
        if not doc:
            raise HTTPException(status_code=404, detail="Document not found")
        
        FileService.delete_file(doc.storage_path)
        db.delete(doc)
        db.commit()
        return {"message": "Document deleted successfully"}

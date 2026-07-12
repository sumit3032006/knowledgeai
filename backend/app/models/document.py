
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, BigInteger
from sqlalchemy.sql import func
from knowledgeai.backend.app.database import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    folder_id = Column(Integer, ForeignKey("folders.id"), nullable=True)
    filename = Column(String(255), nullable=False)
    storage_path = Column(String(512), nullable=False)
    size = Column(BigInteger, nullable=False)
    status = Column(String(50), default="pending")  # pending, processing, completed, failed
    extracted_text_status = Column(String(50), default="not_started") # not_started, processing, completed, failed
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

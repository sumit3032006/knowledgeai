
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DocumentBase(BaseModel):
    filename: str
    folder_id: Optional[int] = None

class DocumentCreate(DocumentBase):
    storage_path: str
    size: int
    user_id: int

class DocumentUpdate(BaseModel):
    filename: Optional[str] = None
    folder_id: Optional[int] = None
    status: Optional[str] = None

class Document(DocumentBase):
    id: int
    user_id: int
    storage_path: str
    size: int
    status: str
    extracted_text_status: str
    uploaded_at: datetime

    class Config:
        from_attributes = True

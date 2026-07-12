
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class FolderBase(BaseModel):
    name: str
    parent_id: Optional[int] = None

class FolderCreate(FolderBase):
    user_id: int

class FolderUpdate(BaseModel):
    name: Optional[str] = None
    parent_id: Optional[int] = None

class Folder(FolderBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

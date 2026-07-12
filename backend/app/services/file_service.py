
import os
import shutil
from fastapi import UploadFile

class FileService:
    UPLOAD_DIR = "uploads"

    @staticmethod
    def save_file(file: UploadFile, user_id: int):
        user_dir = os.path.join(FileService.UPLOAD_DIR, str(user_id))
        os.makedirs(user_dir, exist_ok=True)
        
        file_path = os.path.join(user_dir, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        return file_path

    @staticmethod
    def delete_file(file_path: str):
        if os.path.exists(file_path):
            os.remove(file_path)
            return True
        return False

    @staticmethod
    def get_file_size(file_path: str):
        if os.path.exists(file_path):
            return os.path.getsize(file_path)
        return 0

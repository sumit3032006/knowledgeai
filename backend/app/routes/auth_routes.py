
from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from knowledgeai.backend.app.database import get_db
from knowledgeai.backend.app.schemas.user_schema import UserCreate, User as UserSchema
from knowledgeai.backend.app.controllers.auth_controller import AuthController

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/register", response_model=UserSchema, status_code=status.HTTP_201_CREATED)
async def register(user_in: UserCreate, db: Session = Depends(get_db)):
    return await AuthController.register(user_in, db)

@router.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return await AuthController.login(form_data.username, form_data.password, db)

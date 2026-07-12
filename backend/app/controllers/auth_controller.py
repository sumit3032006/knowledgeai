
from fastapi import HTTPException, status, Depends
from sqlalchemy.orm import Session
from knowledgeai.backend.app.services.auth_service import AuthService
from knowledgeai.backend.app.schemas.user_schema import UserCreate
from knowledgeai.backend.app.core.security import create_access_token

class AuthController:
    @staticmethod
    async def register(user_in: UserCreate, db: Session):
        user = AuthService.get_user_by_email(db, user_in.email)
        if user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        return AuthService.create_user(db, user_in)

    @staticmethod
    async def login(email: str, password: str, db: Session):
        user = AuthService.authenticate_user(db, email, password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password"
            )
        access_token = create_access_token(data={"sub": user.email})
        return {"access_token": access_token, "token_type": "bearer"}


from fastapi import APIRouter, Depends, Body
from knowledgeai.backend.app.core.dependencies import get_current_user
from knowledgeai.backend.app.controllers.ai_features_controller import AIFeaturesController
from knowledgeai.backend.app.models.user import User

router = APIRouter(prefix="/api/ai", tags=["ai-features"])

@router.post("/summary")
async def summarize(text: str = Body(..., embed=True), current_user: User = Depends(get_current_user)):
    return await AIFeaturesController.get_summary(text)

@router.post("/flashcards")
async def flashcards(text: str = Body(..., embed=True), current_user: User = Depends(get_current_user)):
    return await AIFeaturesController.get_flashcards(text)

@router.post("/quiz")
async def quiz(text: str = Body(..., embed=True), current_user: User = Depends(get_current_user)):
    return await AIFeaturesController.get_quiz(text)

@router.get("/search")
async def search(query: str, current_user: User = Depends(get_current_user)):
    return await AIFeaturesController.search_library(current_user.id, query)

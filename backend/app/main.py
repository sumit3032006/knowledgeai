
from fastapi import FastAPI

app = FastAPI()

# API prefix conventions
# /api/auth
# /api/documents
# /api/chat
# /api/ai
# /api/admin

@app.get("/")
async def root():
    return {"message": "Welcome to KnowledgeAI"}

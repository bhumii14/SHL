from fastapi import APIRouter
from app.models import ChatRequest
from app.recommender import recommend_assessment

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "ok"}

@router.post("/chat")
def chat(request: ChatRequest):
    return recommend_assessment(request.messages)
@router.post("/chat")
def chat(request: ChatRequest):
    return recommend_assessment(request.messages)

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from ..dependencies import get_current_user
from ..models import User
from ..ai.assistant import answer_question

router = APIRouter(prefix="/ai", tags=["AI Assistant"])
class QuestionIn(BaseModel):
    question: str = Field(min_length=3, max_length=2000)

@router.post("/ask")
def ask(payload: QuestionIn, user: User = Depends(get_current_user)):
    return {"answer": answer_question(payload.question), "note": "This starter assistant uses rule-based guidance; connect an LLM provider for generative answers."}

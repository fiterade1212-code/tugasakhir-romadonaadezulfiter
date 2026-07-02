from fastapi import APIRouter
from pydantic import BaseModel

from app.chatbot import get_answer

router = APIRouter(
    prefix="/chat",
    tags=["Chatbot"]
)


class Question(BaseModel):
    question: str


@router.post("/")
def chat(data: Question):

    result = get_answer(data.question)

    return {
        "status": "success",
        "question": data.question,
        **result
    }

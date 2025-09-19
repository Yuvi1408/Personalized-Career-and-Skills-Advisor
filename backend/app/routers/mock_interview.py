from fastapi import APIRouter
from pydantic import BaseModel
from app.services.ai_client import mock_interview_response

router = APIRouter()

class InterviewInput(BaseModel):
    question: str
    answer: str

@router.post("/simulate")
async def simulate_interview(data: InterviewInput):
    feedback = mock_interview_response(data.question, data.answer)
    return {
        "question": data.question,
        "answer": data.answer,
        "feedback": feedback
    }

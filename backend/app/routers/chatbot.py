from fastapi import APIRouter
from pydantic import BaseModel
from app.services.ai_client import chatbot_response

router = APIRouter()

class ChatInput(BaseModel):
    message: str
    language: str = "en"

@router.post("/ask")
async def ask_bot(data: ChatInput):
    reply = chatbot_response(data.message, data.language)
    return {"user": data.message, "bot": reply}

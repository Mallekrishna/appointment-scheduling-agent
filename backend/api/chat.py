# backend/api/chat.py
from fastapi import APIRouter

from backend.models.schemas import ChatMessage, AgentResponse
from backend.agent.scheduling_agent import handle_message

router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=AgentResponse)
async def chat_endpoint(msg: ChatMessage):
    """
    Main chat endpoint: POST /api/chat
    (because main.py adds prefix="/api")
    """
    response = await handle_message(msg)
    return response

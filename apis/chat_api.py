from fastapi import APIRouter
from pydantic import BaseModel

from services.llm_service import LLMService

router = APIRouter()  # api路由
service = LLMService()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
async def chat(req: ChatRequest):
    """api入口"""
    result = service.chat(req.message)
    return result

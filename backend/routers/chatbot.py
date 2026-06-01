from fastapi import APIRouter, Depends
from schemas.chatbot import ChatRequest
from services.chatbot_service import chat_with_ai, get_chat_history
from database import get_db
from dependencies import get_current_user

router = APIRouter(
    prefix="/api/ai",
    tags=["Tư vấn Trợ lý ảo (AI Chatbot)"]
)

@router.get("/history", summary="Lấy lịch sử trò chuyện AI của User")
def fetch_history(db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return get_chat_history(current_user["user_id"], db)

@router.post("/chat", summary="Gửi tin nhắn cho AI")
def send_message_to_ai(
    request: ChatRequest, 
    db = Depends(get_db), 
    current_user: dict = Depends(get_current_user)
):
    return chat_with_ai(current_user["user_id"], request, db)
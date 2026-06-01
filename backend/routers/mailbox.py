from fastapi import APIRouter, Depends
from schemas.mailbox import MessageCreate
from services.mailbox_service import get_inbox, send_message, mark_message_as_read
from database import get_db
from dependencies import get_current_user

router = APIRouter(
    prefix="/api/mailbox",
    tags=["Hòm thư nội bộ (Internal Mailbox)"]
)

@router.get("/inbox", summary="Xem hộp thư đến")
def view_inbox(db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return get_inbox(current_user["user_id"], db)

@router.post("/send", summary="Gửi tin nhắn mới")
def create_message(request: MessageCreate, db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return send_message(current_user["user_id"], request, db)

@router.put("/{message_id}/read", summary="Đánh dấu tin nhắn đã đọc")
def mark_read(message_id: int, db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return mark_message_as_read(message_id, current_user["user_id"], db)
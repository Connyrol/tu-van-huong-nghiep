from fastapi import APIRouter, Depends
from schemas.mailbox import MessageCreate # Nhớ đảm bảo bạn có schema này: receiver_id (int), content (str)
from services.mailbox_service import get_inbox, send_message, mark_message_as_read, get_unread_count
from database import get_db
from dependencies import get_current_user

router = APIRouter(prefix="/api/mailbox", tags=["Hòm thư nội bộ"])

@router.get("/inbox", summary="Xem hộp thư đến")
def view_inbox(db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return get_inbox(current_user["user_id"], db)

@router.get("/unread-count", summary="Đếm số thư chưa đọc")
def count_unread(db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return get_unread_count(current_user["user_id"], db)

@router.post("/send", summary="Gửi/Trả lời tin nhắn")
def create_message(request: MessageCreate, db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return send_message(current_user["user_id"], request, db)

@router.put("/{message_id}/read", summary="Đánh dấu đã đọc")
def mark_read(message_id: int, db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return mark_message_as_read(message_id, current_user["user_id"], db)
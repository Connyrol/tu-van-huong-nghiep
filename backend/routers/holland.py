from fastapi import APIRouter, Depends
from schemas.holland import HollandSubmitRequest
from services.holland_service import get_all_questions, calculate_and_save_holland_test
from database import get_db
from dependencies import get_current_user

router = APIRouter(
    prefix="/api/holland",
    tags=["Trắc nghiệm nghề nghiệp (Holland Test)"]
)

@router.get("/questions", summary="Lấy danh sách 30 câu hỏi Holland")
def fetch_questions(db = Depends(get_db)):
    """API này có thể gọi công khai không cần đăng nhập."""
    return get_all_questions(db)

@router.post("/submit", summary="Nộp bài và tính điểm Holland")
def submit_test(
    request: HollandSubmitRequest, 
    db = Depends(get_db), 
    current_user: dict = Depends(get_current_user) # Bắt buộc phải có Token JWT
):
    """
    API này bắt buộc đăng nhập (Gắn Token vào Header).
    Hệ thống sẽ lấy ID của người dùng từ Token để chấm điểm và lưu DB.
    """
    user_id = current_user["user_id"]
    return calculate_and_save_holland_test(user_id, request, db)
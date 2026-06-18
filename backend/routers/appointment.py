from fastapi import APIRouter, Depends
from schemas.appointment import AppointmentCreate, AppointmentStatusUpdate
from services.appointment_service import book_appointment, get_my_appointments, get_consultant_requests, update_appointment_status
from database import get_db
from dependencies import get_current_user, require_consultant

router = APIRouter(
    prefix="/api/appointments",
    tags=["Đặt lịch tư vấn (Appointments)"]
)

# --- PHẦN API DÀNH CHO NGƯỜI DÙNG (USER) ---

@router.post("/book", summary="Đặt lịch tư vấn với chuyên gia")
def book(request: AppointmentCreate, db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    # Bất cứ ai đăng nhập (có Token) đều qua được chốt get_current_user
    return book_appointment(current_user["user_id"], request, db)

@router.get("/my-appointments", summary="Xem danh sách lịch hẹn của tôi")
def my_appointments(db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return get_my_appointments(current_user["user_id"], db)


# --- PHẦN API DÀNH RIÊNG CHO CHUYÊN GIA (CONSULTANT) ---

@router.get("/requests", summary="Xem danh sách yêu cầu đặt lịch (Chỉ Consultant)")
def appointment_requests(db = Depends(get_db), current_user: dict = Depends(require_consultant)):
    # require_consultant tự động lấy role từ Database qua get_current_user_from_db
    return get_consultant_requests(current_user["user_id"], db)

@router.put("/{appointment_id}/status", summary="Duyệt/Từ chối lịch hẹn (Chỉ Consultant)")
def update_appointment(
    appointment_id: int, 
    request: AppointmentStatusUpdate, 
    db = Depends(get_db), 
    current_user: dict = Depends(require_consultant)
):
    # require_consultant tự động lấy role từ Database qua get_current_user_from_db
    return update_appointment_status(appointment_id, current_user["user_id"], request, db)

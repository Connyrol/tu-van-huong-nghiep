from fastapi import APIRouter, Depends, status
from schemas.auth import RegisterRequest, LoginRequest
from services.auth_service import register_user, login_user, get_user_profile
from database import get_db
from dependencies import get_current_user

# Tạo router và gán Tag để hiển thị đẹp trên Swagger UI
router = APIRouter(
    prefix="/api/auth",
    tags=["Xác thực hệ thống (Authentication)"]
)

@router.post("/register", status_code=status.HTTP_201_CREATED, summary="Đăng ký tài khoản mới (UC02)")
def register(user_data: RegisterRequest, db = Depends(get_db)):
    return register_user(user_data, db)

@router.post("/login", summary="Đăng nhập hệ thống cấp Token (UC01)")
def login(credentials: LoginRequest, db = Depends(get_db)):
    return login_user(credentials, db)

@router.get("/profile", summary="Xem thông tin hồ sơ cá nhân")
def view_profile(db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    """
    Yêu cầu gửi kèm Token trong Header.
    API sẽ lấy user_id từ Token để truy vấn Database.
    """
    return get_user_profile(current_user["user_id"], db)
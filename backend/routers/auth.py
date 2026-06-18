from fastapi import APIRouter, Depends, status
from schemas.auth import RegisterRequest, LoginRequest
from services.auth_service import register_user, login_user, get_user_profile
from database import get_db
from dependencies import get_current_user
import pymysql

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

@router.put("/update-profile", summary="Cập nhật ngày sinh và giới tính cho người dùng")
def update_profile(data: dict, db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    cursor = db.cursor()
    try:
        # Thực hiện cập nhật thông tin dựa trên user_id lấy từ token xác thực
        sql = """
            UPDATE users 
            SET full_name = %s, dob = %s, gender = %s 
            WHERE id = %s
        """
        cursor.execute(sql, (data["full_name"], data["dob"], data["gender"], current_user["user_id"]))
        db.commit()
        
        # Lấy lại thông tin mới cập nhật để trả về cho Frontend đồng bộ lại local
        cursor_new = db.cursor(pymysql.cursors.DictCursor)
        cursor_new.execute("SELECT id, full_name, email, dob, gender, role FROM users WHERE id = %s", (current_user["user_id"],))
        updated_user = cursor_new.fetchone()
        cursor_new.close()
        
        return {"message": "Cập nhật hồ sơ thành công!", "user": updated_user}
    finally:
        cursor.close()
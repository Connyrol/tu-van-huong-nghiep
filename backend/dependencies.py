from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
import jwt
import os
import pymysql
from dotenv import load_dotenv
from database import get_db

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "careerguide_super_secret_key_2026")
ALGORITHM = "HS256"

# Cấu hình Bearer Token (Khai báo cho Swagger UI biết URL nào dùng để login lấy token)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme)):
    """
    Trạm gác số 1: Kiểm tra xem người dùng đã đăng nhập chưa.
    Hàm này sẽ bắt Token từ Header của Request, giải mã và trả về thông tin User.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Không thể xác thực thông tin (Token không hợp lệ hoặc đã hết hạn)",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Giải mã Token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")
        role = payload.get("role")
        email = payload.get("email")
        
        if user_id is None:
            raise credentials_exception
            
        return {"user_id": user_id, "role": role, "email": email}
        
    except jwt.PyJWTError:
        raise credentials_exception


def get_current_user_from_db(current_user: dict = Depends(get_current_user), db = Depends(get_db)):
    """
    Kiểm tra role thực tế của user từ Database, 
    tránh trường hợp role đã thay đổi nhưng token cũ vẫn còn hiệu lực.
    """
    cursor = db.cursor()
    try:
        cursor.execute("SELECT id, full_name, email, role FROM users WHERE id = %s", (current_user["user_id"],))
        user = cursor.fetchone()
        if not user:
            raise HTTPException(status_code=401, detail="Tài khoản không tồn tại!")
        return {"user_id": user["id"], "role": user["role"], "email": user["email"]}
    except pymysql.MySQLError:
        raise HTTPException(status_code=500, detail="Lỗi truy vấn Database")
    finally:
        cursor.close()


def require_admin(current_user: dict = Depends(get_current_user_from_db)):
    """
    Trạm gác số 2: Phân quyền dành riêng cho Admin.
    Kiểm tra role từ Database để đảm bảo luôn mới nhất.
    """
    if current_user.get("role") != "Admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="Truy cập bị từ chối! Bạn không có quyền Quản trị viên."
        )
    return current_user


def require_consultant(current_user: dict = Depends(get_current_user_from_db)):
    """
    Trạm gác số 3: Phân quyền dành cho Chuyên gia tư vấn (Admin cũng có quyền này).
    Kiểm tra role từ Database đảm bảo role luôn mới nhất.
    """
    if current_user.get("role") not in ["Consultant", "Admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="Chức năng này chỉ dành cho Chuyên gia tư vấn!"
        )
    return current_user

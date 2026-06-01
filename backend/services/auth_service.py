import pymysql
from fastapi import HTTPException, status
from schemas.auth import RegisterRequest, LoginRequest
from utils import hash_password, verify_password, create_access_token

def register_user(user_data: RegisterRequest, db):
    if user_data.password != user_data.confirm_password:
        raise HTTPException(status_code=400, detail="Mật khẩu xác nhận không trùng khớp!")
    
    cursor = db.cursor()
    try:
        # Kiểm tra Email
        cursor.execute("SELECT id FROM users WHERE email = %s", (user_data.email,))
        if cursor.fetchone():
            raise HTTPException(status_code=400, detail="Email này đã được sử dụng!")
        
        # Thêm mới
        hashed_pwd = hash_password(user_data.password)
        sql_insert = """
            INSERT INTO users (full_name, email, password_hash, dob, gender, role)
            VALUES (%s, %s, %s, %s, %s, 'User')
        """
        cursor.execute(sql_insert, (
            user_data.full_name, user_data.email, hashed_pwd, user_data.dob, user_data.gender
        ))
        return {"message": "Đăng ký tài khoản thành công!"}
    except pymysql.MySQLError as e:
        raise HTTPException(status_code=500, detail=f"Lỗi CSDL: {str(e)}")
    finally:
        cursor.close()

def login_user(credentials: LoginRequest, db):
    cursor = db.cursor()
    try:
        cursor.execute("SELECT id, full_name, email, password_hash, role FROM users WHERE email = %s", (credentials.email,))
        user = cursor.fetchone()
        
        if not user or not verify_password(credentials.password, user["password_hash"]):
            raise HTTPException(status_code=401, detail="Email hoặc mật khẩu không đúng!")
        
        token_data = {"user_id": user["id"], "email": user["email"], "role": user["role"]}
        access_token = create_access_token(data=token_data)
        
        return {
            "message": "Đăng nhập thành công!",
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": user["id"], "full_name": user["full_name"], "email": user["email"], "role": user["role"]
            }
        }
    except pymysql.MySQLError as e:
        raise HTTPException(status_code=500, detail=f"Lỗi CSDL: {str(e)}")
    finally:
        cursor.close()  

def get_user_profile(user_id: int, db):
    cursor = db.cursor()
    try:
        # Lấy thông tin user (ngoại trừ mật khẩu)
        sql = """
            SELECT id, full_name, email, role, dob, gender, current_holland_code, created_at 
            FROM users 
            WHERE id = %s
        """
        cursor.execute(sql, (user_id,))
        user = cursor.fetchone()
        
        if not user:
            raise HTTPException(status_code=404, detail="Không tìm thấy thông tin người dùng")
            
        return user
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi CSDL: {str(e)}")
    finally:
        cursor.close()
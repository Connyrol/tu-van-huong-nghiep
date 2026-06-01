import pymysql
import os
from dotenv import load_dotenv

# Tải các biến từ file .env
load_dotenv()

def get_db_connection():
    """
    Hàm tạo kết nối trực tiếp tới MySQL.
    Sử dụng DictCursor để dữ liệu trả về dưới dạng Dictionary, 
    giúp FastAPI dễ dàng chuyển đổi sang JSON.
    """
    connection = pymysql.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "careerguide"),
        port=int(os.getenv("DB_PORT", 3306)),
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True
    )
    return connection

def get_db():
    """
    Dependency dùng để tiêm (inject) vào các Endpoint (API) của FastAPI.
    Đảm bảo kết nối được tạo khi có request và đóng lại ngay sau khi xử lý xong.
    """
    db = get_db_connection()
    try:
        yield db
    finally:
        db.close()
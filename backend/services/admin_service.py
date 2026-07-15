import pymysql.cursors
from fastapi import HTTPException

def get_dashboard_stats(db):
    cursor = db.cursor(pymysql.cursors.DictCursor)
    try:
        # 1. Đếm tổng số người dùng
        cursor.execute("SELECT COUNT(*) as total_users FROM users")
        total_users = cursor.fetchone()['total_users']
        
        # 2. Đếm số người đã làm bài Test Holland (những người có mã holland_code)
        cursor.execute("SELECT COUNT(*) as total_tests FROM users WHERE current_holland_code IS NOT NULL")
        total_tests = cursor.fetchone()['total_tests']
        
        # 3. Đếm tổng số lịch hẹn trên hệ thống
        cursor.execute("SELECT COUNT(*) as total_appointments FROM appointments")
        total_appointments = cursor.fetchone()['total_appointments']
        
        return {
            "total_users": total_users,
            "total_tests": total_tests,
            "total_appointments": total_appointments
        }
    except pymysql.MySQLError as e:
        raise HTTPException(status_code=500, detail=f"Lỗi truy vấn CSDL: {str(e)}")
    finally:
        cursor.close()
from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from dependencies import get_current_user
import pymysql.cursors

router = APIRouter(prefix="/api/consultants", tags=["Quản lý Đơn Tư vấn viên"])

# 1. API: Người dùng nộp đơn
@router.post("/apply")
def apply_consultant(data: dict, db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    cursor = db.cursor()
    try:
        sql = """
            INSERT INTO consultant_applications (user_id, school, specialization, experience_years, description) 
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (
            current_user["user_id"], 
            data["school"], 
            data["specialization"], 
            data["experience_years"], 
            data["description"]
        ))
        db.commit()
        return {"message": "Nộp đơn thành công! Vui lòng chờ Admin duyệt."}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()

# 2. API: Admin lấy danh sách đơn chờ duyệt
@router.get("/admin/applications")
def get_pending_applications(db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    if current_user["role"] != "Admin":
        raise HTTPException(status_code=403, detail="Chỉ Admin mới có quyền truy cập!")
    
    cursor = db.cursor(pymysql.cursors.DictCursor)
    try:
        # Sửa lại câu SELECT lấy đúng tên cột specialization và description
        sql = """
            SELECT c.id, c.user_id, u.full_name, u.dob, u.email, u.gender, 
                   c.school, c.specialization, c.experience_years, c.description, c.created_at 
            FROM consultant_applications c 
            JOIN users u ON c.user_id = u.id 
            WHERE c.status = 'Pending'
        """
        cursor.execute(sql)
        return cursor.fetchall()
    finally:
        cursor.close()

# 3. API: Admin Duyệt hoặc Từ chối đơn
@router.post("/admin/applications/{app_id}/review")
def review_application(app_id: int, action: dict, db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    if current_user["role"] != "Admin":
        raise HTTPException(status_code=403, detail="Unauthorized")
        
    cursor = db.cursor(pymysql.cursors.DictCursor) # Sử dụng DictCursor đồng nhất
    try:
        # 1. Lấy user_id của chủ nhân đơn đăng ký
        cursor.execute("SELECT user_id FROM consultant_applications WHERE id = %s", (app_id,))
        target_user = cursor.fetchone()
        if not target_user:
            raise HTTPException(status_code=404, detail="Không tìm thấy đơn đăng ký!")
            
        # Trích xuất user_id từ Dictionary
        user_id = target_user["user_id"] 

        if action["status"] == "Approved":
            # Cập nhật trạng thái đơn
            cursor.execute("UPDATE consultant_applications SET status = 'Approved' WHERE id = %s", (app_id,))
            # Nâng cấp role người dùng thành Consultant
            cursor.execute("UPDATE users SET role = 'Consultant' WHERE id = %s", (user_id,))
            
            # Gửi thư chúc mừng kèm Link Meet
            content = f"""Chúc mừng bạn! Đơn đăng ký làm chuyên gia tư vấn của bạn đã được PHÊ DUYỆT.
Chúng tôi thân mời bạn tham gia buổi phỏng vấn/training:
- Hình thức: {action.get('format', 'Online')}
- Thời gian: {action.get('time')} ngày {action.get('date')}
- Link tham gia (Google Meet): https://meet.google.com/khr-cqyt-iae

Hẹn gặp lại bạn!"""
            cursor.execute("INSERT INTO internal_messages (sender_id, receiver_id, content) VALUES (%s, %s, %s)", 
                           (current_user["user_id"], user_id, content))
            
        elif action["status"] == "Rejected":
            # Cập nhật trạng thái đơn thành từ chối
            cursor.execute("UPDATE consultant_applications SET status = 'Rejected' WHERE id = %s", (app_id,))
            # Gửi thư chia buồn
            content = "Chúng tôi rất tiếc phải thông báo rằng đơn đăng ký làm chuyên gia tư vấn của bạn chưa phù hợp với tiêu chí của hệ thống ở thời điểm hiện tại. Hồ sơ của bạn không hợp lệ. Chúc bạn nhiều thành công trên con đường sự nghiệp phía trước!"
            cursor.execute("INSERT INTO internal_messages (sender_id, receiver_id, content) VALUES (%s, %s, %s)", 
                           (current_user["user_id"], user_id, content))
            
        db.commit()
        return {"message": f"Đã xử lý đơn thành công ({action['status']})"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()

# 4. API: Lấy danh sách tất cả consultant (cho User đặt lịch)
@router.get("/list", summary="Lấy danh sách chuyên gia tư vấn")
def get_consultants(db = Depends(get_db)):
    cursor = db.cursor(pymysql.cursors.DictCursor)
    try:
        sql = """
            SELECT id, full_name, email, dob, gender 
            FROM users 
            WHERE role = 'Consultant' 
            ORDER BY full_name ASC
        """
        cursor.execute(sql)
        return cursor.fetchall()
    finally:
        cursor.close()

# Thêm API này vào file router admin của bạn
@router.get("/admin/stats", summary="Lấy số liệu thống kê tổng quan cho Dashboard Admin")
def get_admin_stats(db = Depends(get_db), current_user: dict = Depends(get_current_user)):
    if current_user["role"] != "Admin":
        raise HTTPException(status_code=403, detail="Chỉ Admin mới có quyền truy cập!")
    
    cursor = db.cursor()
    try:
        # 1. Đếm tổng số người dùng hệ thống
        cursor.execute("SELECT COUNT(*) FROM users WHERE role != 'Admin'")
        total_users = cursor.fetchone()[0]
        
        # 2. Đếm tổng số lượt làm bài test Holland
        cursor.execute("SELECT COUNT(*) FROM holland_test_results")
        total_tests = cursor.fetchone()[0]
        
        # 3. Đếm tổng số lịch hẹn tư vấn đã tạo
        cursor.execute("SELECT COUNT(*) FROM appointments")
        total_appointments = cursor.fetchone()[0]
        
        return {
            "total_users": total_users,
            "total_tests": total_tests,
            "total_appointments": total_appointments
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi truy vấn thống kê: {str(e)}")
    finally:
        cursor.close()
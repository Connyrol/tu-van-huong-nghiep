import pymysql
from fastapi import HTTPException
from schemas.appointment import AppointmentCreate, AppointmentStatusUpdate

def book_appointment(user_id: int, request: AppointmentCreate, db):
    cursor = db.cursor()
    try:
        # 1. Lưu lịch hẹn vào bảng appointments với trạng thái Pending
        sql_app = """
            INSERT INTO appointments (user_id, consultant_id, appointment_date, appointment_time, notes, status)
            VALUES (%s, %s, %s, %s, %s, 'Pending')
        """
        cursor.execute(sql_app, (user_id, request.consultant_id, request.appointment_date, request.appointment_time, request.notes))
        
        # 2. Tự động gửi tin nhắn báo cho Chuyên gia biết có người đặt lịch
        sql_msg = """
            INSERT INTO internal_messages (sender_id, receiver_id, subject, content)
            VALUES (%s, %s, %s, %s)
        """
        subject = "Yêu cầu đặt lịch tư vấn mới"
        content = f"Bạn có một yêu cầu đặt lịch hẹn mới vào ngày {request.appointment_date} lúc {request.appointment_time}. Vui lòng vào trang Quản lý lịch hẹn để kiểm tra."
        cursor.execute(sql_msg, (user_id, request.consultant_id, subject, content))
        
        return {"message": "Gửi yêu cầu đặt lịch thành công! Hệ thống đã gửi thông báo đến chuyên gia."}
    except pymysql.MySQLError as e:
        raise HTTPException(status_code=500, detail=f"Lỗi CSDL: {str(e)}")
    finally:
        cursor.close()

def get_my_appointments(user_id: int, db):
    """Truy vấn danh sách lịch mà User đã đặt"""
    cursor = db.cursor()
    try:
        sql = """
            SELECT a.id, a.appointment_date, a.appointment_time, a.status, a.meet_link,
                   u.full_name as consultant_name
            FROM appointments a
            JOIN users u ON a.consultant_id = u.id
            WHERE a.user_id = %s
            ORDER BY a.appointment_date DESC, a.appointment_time DESC
        """
        cursor.execute(sql, (user_id,))
        return cursor.fetchall()
    finally:
        cursor.close()

def get_consultant_requests(consultant_id: int, db):
    """Truy vấn danh sách User đang chờ Consultant duyệt"""
    cursor = db.cursor()
    try:
        sql = """
            SELECT a.id, a.appointment_date, a.appointment_time, a.notes, a.status,
                   u.full_name as user_name, u.email as user_email
            FROM appointments a
            JOIN users u ON a.user_id = u.id
            WHERE a.consultant_id = %s
            ORDER BY a.created_at DESC
        """
        cursor.execute(sql, (consultant_id,))
        return cursor.fetchall()
    finally:
        cursor.close()

def update_appointment_status(appointment_id: int, consultant_id: int, request: AppointmentStatusUpdate, db):
    cursor = db.cursor()
    try:
        # 1. Lấy thông tin lịch hẹn để đảm bảo Consultant không duyệt nhầm lịch của người khác
        cursor.execute("SELECT user_id, appointment_date, appointment_time FROM appointments WHERE id = %s AND consultant_id = %s", (appointment_id, consultant_id))
        appointment = cursor.fetchone()
        if not appointment:
            raise HTTPException(status_code=404, detail="Không tìm thấy lịch hẹn hoặc bạn không có quyền duyệt!")
        
        # 2. Cập nhật trạng thái và link Meet
        sql_update = "UPDATE appointments SET status = %s, meet_link = %s WHERE id = %s"
        cursor.execute(sql_update, (request.status, request.meet_link, appointment_id))

        # 3. Tự động gửi tin nhắn báo kết quả cho User
        status_vi = "ĐƯỢC CHẤP NHẬN" if request.status == 'Approved' else "BỊ TỪ CHỐI"
        sql_msg = """
            INSERT INTO internal_messages (sender_id, receiver_id, subject, content)
            VALUES (%s, %s, %s, %s)
        """
        subject = f"Kết quả đặt lịch tư vấn: {status_vi}"
        content = f"Lịch hẹn ngày {appointment['appointment_date']} lúc {appointment['appointment_time']} của bạn đã {status_vi}."
        if request.meet_link:
            content += f" Link Google Meet của bạn là: {request.meet_link}. Vui lòng tham gia đúng giờ!"

        cursor.execute(sql_msg, (consultant_id, appointment['user_id'], subject, content))

        return {"message": "Cập nhật trạng thái lịch hẹn thành công!"}
    except pymysql.MySQLError as e:
        raise HTTPException(status_code=500, detail=f"Lỗi CSDL: {str(e)}")
    finally:
        cursor.close()
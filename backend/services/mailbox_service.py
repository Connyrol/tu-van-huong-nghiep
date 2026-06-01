import pymysql
from fastapi import HTTPException
from schemas.mailbox import MessageCreate

def get_inbox(user_id: int, db):
    """Lấy danh sách tin nhắn gửi đến (Hộp thư đến)"""
    cursor = db.cursor()
    try:
        sql = """
            SELECT m.id, m.subject, m.content, m.is_read, m.created_at,
                   u.id as sender_id, u.full_name as sender_name, u.role as sender_role
            FROM internal_messages m
            JOIN users u ON m.sender_id = u.id
            WHERE m.receiver_id = %s
            ORDER BY m.created_at DESC
        """
        cursor.execute(sql, (user_id,))
        return cursor.fetchall()
    finally:
        cursor.close()

def send_message(sender_id: int, request: MessageCreate, db):
    """Gửi một tin nhắn mới"""
    cursor = db.cursor()
    try:
        # Kiểm tra xem người nhận có tồn tại không
        cursor.execute("SELECT id FROM users WHERE id = %s", (request.receiver_id,))
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="Không tìm thấy người nhận!")

        sql_insert = """
            INSERT INTO internal_messages (sender_id, receiver_id, subject, content)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(sql_insert, (sender_id, request.receiver_id, request.subject, request.content))
        return {"message": "Gửi tin nhắn thành công!"}
    except pymysql.MySQLError as e:
        raise HTTPException(status_code=500, detail=f"Lỗi CSDL: {str(e)}")
    finally:
        cursor.close()

def mark_message_as_read(message_id: int, user_id: int, db):
    """Đánh dấu tin nhắn là đã đọc (Chỉ người nhận mới có quyền)"""
    cursor = db.cursor()
    try:
        # Kiểm tra tin nhắn có phải của user này không
        cursor.execute("SELECT id FROM internal_messages WHERE id = %s AND receiver_id = %s", (message_id, user_id))
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="Tin nhắn không tồn tại hoặc bạn không có quyền truy cập!")
            
        sql_update = "UPDATE internal_messages SET is_read = TRUE WHERE id = %s"
        cursor.execute(sql_update, (message_id,))
        return {"message": "Đã đánh dấu đọc tin nhắn."}
    except pymysql.MySQLError as e:
        raise HTTPException(status_code=500, detail=f"Lỗi CSDL: {str(e)}")
    finally:
        cursor.close()
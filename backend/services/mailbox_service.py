from fastapi import HTTPException
import pymysql

def get_inbox(user_id: int, db):
    cursor = db.cursor(pymysql.cursors.DictCursor)
    try:
        # JOIN với users để lấy tên và quyền của người gửi
        sql = """
            SELECT m.id, m.sender_id, m.receiver_id, m.subject, m.content, m.is_read, m.created_at,
                   u.full_name as sender_name, u.role as sender_role
            FROM internal_messages m
            JOIN users u ON m.sender_id = u.id
            WHERE m.receiver_id = %s
            ORDER BY m.created_at DESC
        """
        cursor.execute(sql, (user_id,))
        return cursor.fetchall()
    finally:
        cursor.close()

def send_message(sender_id: int, request, db):
    cursor = db.cursor()
    try:
        sql = "INSERT INTO internal_messages (sender_id, receiver_id, subject, content) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (sender_id, request.receiver_id, request.subject, request.content))
        db.commit()
        return {"message": "Đã gửi tin nhắn thành công"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()

def mark_message_as_read(message_id: int, user_id: int, db):
    cursor = db.cursor()
    try:
        # Chỉ người nhận mới được phép đánh dấu đã đọc
        sql = "UPDATE internal_messages SET is_read = TRUE WHERE id = %s AND receiver_id = %s"
        cursor.execute(sql, (message_id, user_id))
        db.commit()
        return {"message": "Đã đánh dấu đọc"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()

def get_unread_count(user_id: int, db):
    cursor = db.cursor()
    try:
        cursor.execute("SELECT COUNT(*) FROM internal_messages WHERE receiver_id = %s AND is_read = FALSE", (user_id,))
        count = cursor.fetchone()[0]
        return {"unread_count": count}
    finally:
        cursor.close()
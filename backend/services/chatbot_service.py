import pymysql
import os
from fastapi import HTTPException
import google.generativeai as genai
from schemas.chatbot import ChatRequest

# Cấu hình Google Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def get_chat_history(user_id: int, db):
    """Lấy lịch sử trò chuyện cũ của User để nạp vào Context cho AI"""
    cursor = db.cursor()
    try:
        cursor.execute(
            "SELECT role, content FROM ai_chat_history WHERE user_id = %s ORDER BY created_at ASC", 
            (user_id,)
        )
        return cursor.fetchall()
    finally:
        cursor.close()

def chat_with_ai(user_id: int, request: ChatRequest, db):
    cursor = db.cursor()
    try:
        # 1. Rút trích Hồ sơ cá nhân và kết quả Holland của User
        cursor.execute("SELECT full_name, dob, gender, current_holland_code FROM users WHERE id = %s", (user_id,))
        user_profile = cursor.fetchone()
        
        # 2. Xây dựng System Prompt (Prompt Ẩn cá nhân hóa)
        holland_info = f"Mã Holland của học sinh này là {user_profile['current_holland_code']}." if user_profile['current_holland_code'] else "Học sinh này chưa làm bài trắc nghiệm Holland, hãy khuyên họ làm bài test trên website để bạn tư vấn chính xác hơn."
        
        system_prompt = f"""
        Bạn là một Chuyên gia Tư vấn Hướng nghiệp xuất sắc của hệ thống CareerGuide.
        Thông tin khách hàng bạn đang tư vấn:
        - Tên: {user_profile['full_name']}
        - Giới tính: {user_profile['gender']}
        - Ngày sinh: {user_profile['dob']}
        - Dữ liệu nghề nghiệp: {holland_info}
        
        Nhiệm vụ của bạn: Trả lời câu hỏi của khách hàng một cách thân thiện, chuyên nghiệp, truyền cảm hứng và dựa sát vào đặc điểm tính cách Holland của họ. Trả lời bằng tiếng Việt.
        """

        # 3. Nạp lịch sử trò chuyện cũ vào định dạng của Gemini
        raw_history = get_chat_history(user_id, db)
        gemini_history = []
        for msg in raw_history:
            # Gemini dùng 'user' và 'model'
            role = 'user' if msg['role'] == 'User' else 'model'
            gemini_history.append({"role": role, "parts": [msg['content']]})

        # 4. Khởi tạo Mô hình AI với Context và System Prompt
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            system_instruction=system_prompt
        )
        chat = model.start_chat(history=gemini_history)

        # 5. Gửi tin nhắn mới tới AI và nhận phản hồi
        response = chat.send_message(request.message)
        ai_reply = response.text

        # 6. Lưu tin nhắn của User và AI vào Database
        sql_insert = "INSERT INTO ai_chat_history (user_id, role, content) VALUES (%s, %s, %s)"
        cursor.execute(sql_insert, (user_id, 'User', request.message))
        cursor.execute(sql_insert, (user_id, 'Assistant', ai_reply))

        return {
            "reply": ai_reply
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi AI Server: {str(e)}")
    finally:
        cursor.close()
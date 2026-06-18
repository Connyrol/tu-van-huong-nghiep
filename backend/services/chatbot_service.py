import pymysql
import os
import random
from fastapi import HTTPException
import google.generativeai as genai
from schemas.chatbot import ChatRequest

# Lấy danh sách API Key từ biến môi trường (hỗ trợ nhiều key, cách nhau bằng dấu phẩy)
GEMINI_API_KEYS_RAW = os.getenv("GEMINI_API_KEYS", "")
API_KEY_LIST = [key.strip() for key in GEMINI_API_KEYS_RAW.split(",") if key.strip()]

# Cấu hình Google Gemini API với key đầu tiên
if API_KEY_LIST:
    genai.configure(api_key=API_KEY_LIST[0])

def get_chat_history(user_id: int, db):
    """Lấy lịch sử trò chuyện cũ của User để nạp vào Context cho AI"""
    cursor = db.cursor(pymysql.cursors.DictCursor)
    try:
        cursor.execute(
            "SELECT role, content FROM ai_chat_history WHERE user_id = %s ORDER BY created_at ASC", 
            (user_id,)
        )
        return cursor.fetchall()
    finally:
        cursor.close()

def chat_with_ai(user_id: int, request: ChatRequest, db):
    # SỬ DỤNG DictCursor
    cursor = db.cursor(pymysql.cursors.DictCursor)
    try:
        if not API_KEY_LIST:
            raise HTTPException(status_code=500, detail="Chưa cấu hình GEMINI_API_KEYS trong file .env!")

        # 1. Rút trích Hồ sơ cá nhân và kết quả Holland của User
        cursor.execute("SELECT full_name, dob, gender, current_holland_code FROM users WHERE id = %s", (user_id,))
        user_profile = cursor.fetchone()
        
        if not user_profile:
            raise HTTPException(status_code=404, detail="Không tìm thấy thông tin người dùng")
        
        # 2. Xây dựng System Prompt (Prompt Ẩn cá nhân hóa)
        holland_code = user_profile.get('current_holland_code')
        holland_info = f"Mã Holland của học sinh này là {holland_code}." if holland_code else "Học sinh này chưa làm bài trắc nghiệm Holland, hãy khuyên họ làm bài test trên website để bạn tư vấn chính xác hơn."
        
        system_prompt = f"""
        Bạn là một Chuyên gia Tư vấn Hướng nghiệp xuất sắc của hệ thống CareerGuide.
        Thông tin khách hàng bạn đang tư vấn:
        - Tên: {user_profile.get('full_name', 'Học sinh')}
        - Giới tính: {user_profile.get('gender', 'Chưa rõ')}
        - Ngày sinh: {user_profile.get('dob', 'Chưa rõ')}
        - Dữ liệu nghề nghiệp: {holland_info}
        
        Nhiệm vụ của bạn: Trả lời câu hỏi của khách hàng một cách thân thiện, chuyên nghiệp, truyền cảm hứng và dựa sát vào đặc điểm tính cách Holland của họ. Trả lời bằng tiếng Việt. Trình bày rõ ràng, dễ đọc.
        """

        # 3. Nạp lịch sử trò chuyện cũ vào định dạng của Gemini
        raw_history = get_chat_history(user_id, db)
        gemini_history = []
        for msg in raw_history:
            role = 'user' if msg['role'] == 'User' else 'model'
            gemini_history.append({"role": role, "parts": [msg['content']]})

        # 4. Khởi tạo Mô hình AI với Key Rotation (tự động thử key khác nếu key hiện tại lỗi)
        last_error = None
        for attempt, api_key in enumerate(API_KEY_LIST):
            try:
                if attempt > 0:
                    genai.configure(api_key=api_key)  # Chuyển sang key khác

                model = genai.GenerativeModel(
                    model_name="gemini-2.5-flash",
                    system_instruction=system_prompt
                )
                chat = model.start_chat(history=gemini_history)

                # 5. Gửi tin nhắn mới tới AI và nhận phản hồi
                response = chat.send_message(request.message)
                ai_reply = response.text

                # 6. Lưu tin nhắn vào Database
                sql_insert = "INSERT INTO ai_chat_history (user_id, role, content) VALUES (%s, %s, %s)"
                cursor.execute(sql_insert, (user_id, 'User', request.message))
                cursor.execute(sql_insert, (user_id, 'Assistant', ai_reply))
                db.commit()

                return {"reply": ai_reply}

            except Exception as e:
                last_error = e
                continue  # Thử key tiếp theo

        # Nếu tất cả các key đều lỗi
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Tất cả API Key đều lỗi! Lỗi cuối: {str(last_error)}")
        
    except HTTPException:
        # Nếu là HTTPException do chúng ta tự raise (404, 500...), throw lại luôn
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Lỗi AI Server: {str(e)}")
    finally:
        cursor.close()

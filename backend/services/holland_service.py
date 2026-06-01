import pymysql
from fastapi import HTTPException
from schemas.holland import HollandSubmitRequest

def get_all_questions(db):
    cursor = db.cursor()
    try:
        cursor.execute("SELECT id, content, category FROM holland_questions ORDER BY RAND()")
        return cursor.fetchall()
    except pymysql.MySQLError as e:
        raise HTTPException(status_code=500, detail=f"Lỗi CSDL: {str(e)}")
    finally:
        cursor.close()

def calculate_and_save_holland_test(user_id: int, request: HollandSubmitRequest, db):
    cursor = db.cursor()
    try:
        # 1. Lấy mapping (ID câu hỏi -> Nhóm tính cách) từ DB để đối chiếu
        cursor.execute("SELECT id, category FROM holland_questions")
        question_dict = {row['id']: row['category'] for row in cursor.fetchall()}
        
        # 2. Khởi tạo bộ đếm điểm
        scores = {'R': 0, 'I': 0, 'A': 0, 'S': 0, 'E': 0, 'C': 0}
        
        # 3. Tính tổng điểm dựa trên mảng câu trả lời của User gửi lên
        for ans in request.answers:
            category = question_dict.get(ans.question_id)
            if category:
                scores[category] += ans.score  # ans.score là giá trị từ -2 đến 2
                
        # 4. Thuật toán tìm 3 chữ cái cao điểm nhất (Top 3)
        # Sắp xếp theo điểm giảm dần (-item[1]), nếu bằng điểm thì ưu tiên chữ cái theo Alphabet (item[0])
        sorted_scores = sorted(scores.items(), key=lambda item: (-item[1], item[0]))
        final_holland_code = "".join([item[0] for item in sorted_scores[:3]])
        
        # 5. Lưu kết quả chi tiết vào bảng holland_test_results
        sql_insert = """
            INSERT INTO holland_test_results 
            (user_id, score_r, score_i, score_a, score_s, score_e, score_c, holland_code)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql_insert, (
            user_id, 
            scores['R'], scores['I'], scores['A'], scores['S'], scores['E'], scores['C'], 
            final_holland_code
        ))
        
        # 6. Cập nhật mã Holland mới nhất cho User này (Để sau này AI đọc được)
        sql_update_user = "UPDATE users SET current_holland_code = %s WHERE id = %s"
        cursor.execute(sql_update_user, (final_holland_code, user_id))
        
        return {
            "message": "Nộp bài thành công!",
            "scores": scores,
            "holland_code": final_holland_code
        }
        
    except pymysql.MySQLError as e:
        raise HTTPException(status_code=500, detail=f"Lỗi CSDL: {str(e)}")
    finally:
        cursor.close()
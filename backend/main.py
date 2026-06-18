from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import auth, holland, appointment, chatbot, mailbox, admin

# 1. Khởi tạo ứng dụng FastAPI với Metadata
app = FastAPI(
    title="CareerGuide Website Project API", 
    version="1.0.0",
    description="Hệ thống API phục vụ Ứng dụng Web tư vấn hướng nghiệp",
    openapi_tags=[
        {"name": "Xác thực hệ thống (Authentication)", "description": "Quản lý luồng Đăng ký, Đăng nhập và Cấp phát Token"}
    ]
)

# 2. Cấu hình CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Nhúng các Routers vào hệ thống chính

app.include_router(auth.router)
app.include_router(holland.router)
app.include_router(appointment.router)
app.include_router(chatbot.router)
app.include_router(mailbox.router)
app.include_router(admin.router)
# Endpoint kiểm tra sức khỏe hệ thống
@app.get("/", include_in_schema=False)
def read_root():
    return {"message": "API Đang hoạt động tốt với cấu trúc Layered Architecture!"}
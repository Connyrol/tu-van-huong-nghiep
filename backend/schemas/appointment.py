from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import date, time

# Form dành cho User khi gửi yêu cầu đặt lịch
class AppointmentCreate(BaseModel):
    consultant_id: int
    appointment_date: date
    appointment_time: time
    notes: Optional[str] = None

# Form dành cho Consultant khi Duyệt/Từ chối lịch
class AppointmentStatusUpdate(BaseModel):
    status: str  # Chỉ nhận 'Approved' hoặc 'Rejected'
    meet_link: Optional[str] = None  # Nếu Approved thì gửi kèm link Google Meet

    @field_validator('status')
    @classmethod
    def validate_status(cls, v):
        if v not in ['Approved', 'Rejected']:
            raise ValueError('Status chỉ chấp nhận "Approved" hoặc "Rejected"')
        return v

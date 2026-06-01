from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date

class RegisterRequest(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    confirm_password: str
    dob: Optional[date] = None
    gender: Optional[str] = None

class LoginRequest(BaseModel):
    email: EmailStr
    password: str
from pydantic import BaseModel
from typing import Optional

class MessageCreate(BaseModel):
    receiver_id: int
    subject: str
    content: str
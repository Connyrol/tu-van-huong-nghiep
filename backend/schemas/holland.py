from pydantic import BaseModel, field_validator
from typing import List

class AnswerItem(BaseModel):
    question_id: int
    score: int  # Thang điểm Likert: -2 (Rất không đồng ý) đến +2 (Rất đồng ý)

    @field_validator('score')
    @classmethod
    def validate_score_range(cls, v):
        if v < -2 or v > 2:
            raise ValueError('Score phải nằm trong khoảng từ -2 đến 2')
        return v

class HollandSubmitRequest(BaseModel):
    answers: List[AnswerItem]
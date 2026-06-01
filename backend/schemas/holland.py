from pydantic import BaseModel
from typing import List

class AnswerItem(BaseModel):
    question_id: int
    score: int  # Thang điểm Likert: -2 (Rất không đồng ý) đến +2 (Rất đồng ý)

class HollandSubmitRequest(BaseModel):
    answers: List[AnswerItem]
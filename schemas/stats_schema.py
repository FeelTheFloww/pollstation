from pydantic import BaseModel
from typing import List, Optional

class ResultOption(BaseModel):
    id: int
    text: str
    votes: int
    percent: float

class ResultResponse(BaseModel):
    poll_id: int
    total: int
    options: List[ResultOption]

class TopPoll(BaseModel):
    id: int
    question: str

class StatsResponse(BaseModel):
    polls: int
    votes: int
    top_poll: Optional[TopPoll]
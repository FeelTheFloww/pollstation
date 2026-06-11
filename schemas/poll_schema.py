from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class PollCreate(BaseModel):
    question: str = Field(min_length=1, max_length=255)
    options: List[str] = Field(min_length=2)
    closes_at: Optional[datetime] = Field(default=None, examples=["2027-01-01T00:00:00"])

class OptionResponse(BaseModel):
    id: int
    text: str

    model_config = {"from_attributes": True}

class PollResponse(BaseModel):
    id: int
    question: str
    status: str
    closes_at: Optional[datetime]

    model_config = {"from_attributes": True}

class PollDetailResponse(PollResponse):
    options: List[OptionResponse]

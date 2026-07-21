from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    name: str

class UserCreate(UserBase):
    password: str
    role: str = "student"
    level: str = "beginner"

class UserOut(UserBase):
    id: int
    role: str
    level: str
    xp: int
    streak: int
    avatar: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# Practice Schemas
class PracticeCreate(BaseModel):
    module_type: str
    practice_id: str = "writing-analysis"
    score: int
    metrics: str # JSON string
    feedback: str

class PracticeOut(PracticeCreate):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

# AI Schemas
class AnalyzeRequest(BaseModel):
    prompt: str
    text: str
    practice_id: str = "writing-analysis"


class ContentRequest(BaseModel):
    prompt: str
    practice_id: str

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[ChatMessage]


class PracticeSummary(BaseModel):
    id: int
    module_type: str
    practice_id: str
    score: int
    feedback: str
    created_at: datetime

    class Config:
        from_attributes = True


class UserProgressOut(BaseModel):
    total_practices: int
    average_score: float
    total_modules: int
    recent_practices: List[PracticeSummary]
    module_averages: dict[str, float]

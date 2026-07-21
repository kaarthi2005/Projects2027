from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    name = Column(String)
    role = Column(String, default="student") # student, teacher, admin
    level = Column(String, default="beginner") # beginner, intermediate, advanced
    
    # Gamification
    xp = Column(Integer, default=0)
    streak = Column(Integer, default=0)
    avatar = Column(String, default="NA")
    
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    practices = relationship("PracticeSession", back_populates="user")

class PracticeSession(Base):
    __tablename__ = "practice_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    module_type = Column(String) # speaking, listening, reading, writing
    practice_id = Column(String) # e.g., "formal-emails"
    
    score = Column(Integer, default=0)
    metrics = Column(String) # JSON string of metrics
    feedback = Column(String) # AI generated feedback
    
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="practices")

from sqlalchemy import Column, Integer, String, JSON, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base
from pydantic import BaseModel
from typing import List, Optional, Literal
from datetime import datetime

# SQLAlchemy Models

class TestSessionDB(Base):
    __tablename__ = "test_sessions"

    id = Column(String, primary_key=True, index=True)
    mode = Column(String)  # "single" | "all"
    selected_topic = Column(String, nullable=True)
    question_count = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="ongoing")  # "ongoing" | "submitted"
    score = Column(Integer, nullable=True)
    time_taken_seconds = Column(Integer, nullable=True)
    
    # Store questions and answers as JSON for simplicity in this lightweight app
    # In a larger app, we might normalize this, but JSON is fine here.
    questions_json = Column(JSON) 
    answers_json = Column(JSON, nullable=True)

# Pydantic Schemas

class QuestionOption(BaseModel):
    id: str
    text: str

class Question(BaseModel):
    id: str
    type: str
    topic: str
    prompt: str
    options: List[QuestionOption]
    correctOptionId: str
    explanation: Optional[str] = None
    metadata: Optional[dict] = None

class CreateTestRequest(BaseModel):
    mode: Literal["single", "all"]
    topic: Optional[str] = None
    question_count: int
    difficulty: Literal["easy", "mixed", "hard"]

class SubmitTestRequest(BaseModel):
    sessionId: str
    answers: List[dict] # { "questionId": "...", "selectedOptionId": "..." }
    timeTakenSeconds: int

class TestSessionResponse(BaseModel):
    id: str
    mode: str
    selectedTopic: Optional[str]
    questionCount: int
    createdAt: datetime
    questions: List[Question]
    status: str

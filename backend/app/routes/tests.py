from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import TestSessionDB, CreateTestRequest, SubmitTestRequest, TestSessionResponse, Question
from ..services.openrouter import generate_questions
import uuid
import json
from datetime import datetime

router = APIRouter()

@router.post("/create", response_model=TestSessionResponse)
def create_test(request: CreateTestRequest, db: Session = Depends(get_db)):
    # Generate questions
    questions = generate_questions(request.topic, request.question_count, request.difficulty)
    
    session_id = str(uuid.uuid4())
    
    db_session = TestSessionDB(
        id=session_id,
        mode=request.mode,
        selected_topic=request.topic,
        question_count=len(questions),
        questions_json=questions, # SQLAlchemy handles JSON serialization if using appropriate type, or we dump it
        status="ongoing"
    )
    
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    
    return TestSessionResponse(
        id=db_session.id,
        mode=db_session.mode,
        selectedTopic=db_session.selected_topic,
        questionCount=db_session.question_count,
        createdAt=db_session.created_at,
        questions=[Question(**q) for q in db_session.questions_json],
        status=db_session.status
    )

@router.get("/{session_id}", response_model=TestSessionResponse)
def get_test(session_id: str, db: Session = Depends(get_db)):
    db_session = db.query(TestSessionDB).filter(TestSessionDB.id == session_id).first()
    if not db_session:
        raise HTTPException(status_code=404, detail="Test session not found")
        
    return TestSessionResponse(
        id=db_session.id,
        mode=db_session.mode,
        selectedTopic=db_session.selected_topic,
        questionCount=db_session.question_count,
        createdAt=db_session.created_at,
        questions=[Question(**q) for q in db_session.questions_json],
        status=db_session.status
    )

@router.post("/submit")
def submit_test(request: SubmitTestRequest, db: Session = Depends(get_db)):
    db_session = db.query(TestSessionDB).filter(TestSessionDB.id == request.sessionId).first()
    if not db_session:
        raise HTTPException(status_code=404, detail="Test session not found")
    
    questions = db_session.questions_json
    answers = request.answers
    
    score = 0
    correct_count = 0
    
    # Simple scoring
    answer_map = {a['questionId']: a['selectedOptionId'] for a in answers}
    
    for q in questions:
        qid = q['id']
        if qid in answer_map:
            if answer_map[qid] == q['correctOptionId']:
                score += 1
                correct_count += 1
    
    db_session.answers_json = answers
    db_session.score = score
    db_session.time_taken_seconds = request.timeTakenSeconds
    db_session.status = "submitted"
    
    db.commit()
    
    return {
        "sessionId": db_session.id,
        "score": score,
        "total": len(questions),
        "percentage": (score / len(questions)) * 100 if len(questions) > 0 else 0
    }

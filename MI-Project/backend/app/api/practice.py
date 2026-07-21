import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.core.security import get_current_user
from app.models import PracticeSession, User
from app.schemas import AnalyzeRequest, ChatRequest, ContentRequest
from app.services.ollama import ollama_service

router = APIRouter()

@router.post("/analyze-writing")
async def analyze_writing_practice(
    request: AnalyzeRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Endpoint to receive text from the Writing Module, send it to Ollama for analysis, 
    and return structured feedback.
    """
    if not request.text or len(request.text.strip()) < 20:
        raise HTTPException(status_code=400, detail="Text is too short for meaningful analysis.")
        
    analysis_result = await ollama_service.analyze_writing(request.text, request.prompt, request.practice_id)

    practice_session = PracticeSession(
        user_id=current_user.id,
        module_type="writing",
        practice_id=request.practice_id,
        score=int(analysis_result.get("overallScore", 0)),
        metrics=json.dumps(analysis_result.get("metrics", {})),
        feedback=analysis_result.get("feedback", ""),
    )
    db.add(practice_session)
    db.commit()
    db.refresh(practice_session)

    return {**analysis_result, "practiceSessionId": practice_session.id}


@router.post("/analyze-speaking")
async def analyze_speaking_practice(
    request: AnalyzeRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if not request.text or len(request.text.strip()) < 20:
        raise HTTPException(status_code=400, detail="Transcript is too short for meaningful analysis.")

    analysis_result = await ollama_service.analyze_speaking(request.text, request.prompt)

    practice_session = PracticeSession(
        user_id=current_user.id,
        module_type="speaking",
        practice_id=request.practice_id,
        score=int(analysis_result.get("overallScore", 0)),
        metrics=json.dumps(analysis_result.get("metrics", {})),
        feedback=analysis_result.get("feedback", ""),
    )
    db.add(practice_session)
    db.commit()
    db.refresh(practice_session)

    return {**analysis_result, "practiceSessionId": practice_session.id}

@router.post("/chat")
async def chat_with_tutor(request: ChatRequest):
    """
    Endpoint for the AI Chatbot tutor.
    """
    if not request.messages:
        raise HTTPException(status_code=400, detail="No messages provided.")
        
    response_text = await ollama_service.chat(request.messages)
    return {"reply": response_text}


@router.post("/generate-reading")
async def generate_reading_content(request: ContentRequest, current_user: User = Depends(get_current_user)):
    prompt = request.prompt.strip() or "Generate a reading passage for English learners."
    return await ollama_service.generate_reading_content(prompt, request.practice_id or "")


@router.post("/generate-listening")
async def generate_listening_content(request: ContentRequest, current_user: User = Depends(get_current_user)):
    prompt = request.prompt.strip() or "Generate a listening passage and comprehension questions for English learners."
    return await ollama_service.generate_listening_content(prompt, request.practice_id or "")

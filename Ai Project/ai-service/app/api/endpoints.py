from fastapi import APIRouter, UploadFile, File, Form
from app.services.pdf_parser import extract_text_from_pdf
from app.services.langchain_agent import analyze_gap, ask_question
from pydantic import BaseModel

router = APIRouter()

class ChatRequest(BaseModel):
    user_message: str
    chat_history: list

@router.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    # 1. Parse PDF
    pdf_content = await file.read()
    resume_text = extract_text_from_pdf(pdf_content)
    
    # 2. Perform Gap Analysis (Mocked for now)
    analysis_result = analyze_gap(resume_text, job_description)
    
    return {
        "status": "success",
        "resume_text_preview": resume_text[:200] + "...",
        "analysis": analysis_result
    }

@router.post("/chat")
async def chat_with_assistant(request: ChatRequest):
    # Generate next question or response
    response = ask_question(request.user_message, request.chat_history)
    return {"response": response}

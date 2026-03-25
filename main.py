import os
import uuid
import shutil
from fastapi import FastAPI, HTTPException, UploadFile, File, Form, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Dict, Any, Optional

import input_processing
import ai_engine
import quiz_generator
import utils

app = FastAPI(title="AI Study Material Generator API")

# Add CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temp storage for exports
EXPORT_DIR = "exports"
if not os.path.exists(EXPORT_DIR):
    os.makedirs(EXPORT_DIR)

class Config(BaseModel):
    topic: str
    difficulty: str
    style: str
    length: str
    language: str = "English"

class StudySession(BaseModel):
    summary: str
    notes: str
    flashcards: List[Dict[str, str]]
    mcqs: List[Dict[str, Any]]
    revision_plan: str
    topic: str

# In-memory session "database" for local demo
sessions = {}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    filename = file.filename
    content = await file.read()
    
    if filename.endswith(".pdf"):
        text = input_processing.extract_text_from_pdf(content)
    elif filename.endswith(".docx"):
        text = input_processing.extract_text_from_docx(content)
    elif filename.endswith(".txt"):
        text = content.decode("utf-8")
    else:
        raise HTTPException(status_code=400, detail="Unsupported file format")
    
    return {"text": text, "filename": filename}

@app.post("/generate")
async def generate_content(
    config_json: str = Form(...), 
    text: str = Form(None), 
    syllabus: str = Form(None)
):
    import json
    config_dict = json.loads(config_json)
    config = Config(**config_dict)
    
    source_text = text or syllabus or config.topic
    
    # Simple chunking for very large texts
    # For now, we'll use a manageable excerpt
    if len(source_text) > 12000:
        source_text = source_text[:12000]

    try:
        # Generate tasks in sequence (or you can use asyncio.gather for speed)
        summary = ai_engine.generate_study_summary(source_text, config)
        notes = ai_engine.generate_detailed_notes(source_text, config)
        flashcards = ai_engine.generate_flashcards(source_text, config)
        mcqs = ai_engine.generate_mcqs(source_text, config)
        revision_plan = ai_engine.generate_revision_plan(source_text, config)

        session_id = str(uuid.uuid4())
        sessions[session_id] = {
            "summary": summary,
            "notes": notes,
            "flashcards": flashcards,
            "mcqs": mcqs,
            "revision_plan": revision_plan,
            "topic": config.topic
        }

        return {"sessionId": session_id, "data": sessions[session_id]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/quiz/score")
def score_quiz(user_answers: List[int], session_id: str):
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    correct_answers = [m['answer'] for m in sessions[session_id]['mcqs']]
    return quiz_generator.score_quiz(user_answers, correct_answers)

@app.get("/export/pdf/{session_id}")
def export_pdf(session_id: str):
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session = sessions[session_id]
    topic = session['topic']
    filename = f"{utils.clean_filename(topic)}_{session_id[:8]}.pdf"
    file_path = os.path.join(EXPORT_DIR, filename)
    
    utils.export_notes_to_pdf(session['notes'], session['summary'], topic, file_path)
    
    return FileResponse(file_path, media_type='application/pdf', filename=filename)

@app.get("/health")
def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

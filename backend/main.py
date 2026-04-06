from fastapi import FastAPI, Depends, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import os

from app import models, schemas
from app.database import engine, get_db
from app.services.parser import extract_text_from_file, parse_resume
from app.services.matcher import calculate_match

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Recruitment & Hiring System")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Since it's local we allow all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/jobs/", response_model=schemas.JobDescriptionResponse)
def create_job(job: schemas.JobDescriptionCreate, db: Session = Depends(get_db)):
    db_job = models.JobDescription(**job.dict())
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job

@app.get("/jobs/", response_model=List[schemas.JobDescriptionResponse])
def get_jobs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    jobs = db.query(models.JobDescription).offset(skip).limit(limit).all()
    return jobs

@app.post("/upload-resumes/")
async def upload_resumes(
    job_id: int = Form(...),
    files: List[UploadFile] = File(...),
    db: Session = Depends(get_db)
):
    # Retrieve job description
    job = db.query(models.JobDescription).filter(models.JobDescription.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    processed_candidates = []

    for file in files:
        contents = await file.read()
        
        # Extract text
        text = extract_text_from_file(contents, file.filename)
        
        # Parse text to get details
        details = parse_resume(text)
        
        # Calculate Match
        match_info = calculate_match(
            resume_text=text,
            jd_text=job.description,
            candidate_skills=details["skills"],
            jd_skills_str=job.required_skills
        )
        
        # Save to DB
        cand = models.Candidate(
            job_id=job.id,
            name=details["name"],
            email=details["email"],
            skills=",".join(details["skills"]),
            experience=details["experience"],
            education=details["education"],
            match_score=match_info["match_score"],
            experience_match=match_info["experience_match"],
            missing_skills=",".join(match_info["missing_skills"]),
            recommendation=match_info["recommendation"],
            ai_summary=match_info["ai_summary"],
            resume_text=text
        )
        db.add(cand)
        db.commit()
        db.refresh(cand)
        
        processed_candidates.append(cand)
        
    return {"message": f"Successfully processed {len(files)} resumes.", "candidates": processed_candidates}

@app.get("/candidates/{job_id}", response_model=List[schemas.CandidateResponse])
def get_candidates(job_id: int, db: Session = Depends(get_db)):
    candidates = db.query(models.Candidate).filter(models.Candidate.job_id == job_id).order_by(models.Candidate.match_score.desc()).all()
    return candidates

@app.post("/generate-interview-questions/{candidate_id}")
def generate_interview_questions(candidate_id: int, db: Session = Depends(get_db)):
    cand = db.query(models.Candidate).filter(models.Candidate.id == candidate_id).first()
    if not cand:
        raise HTTPException(status_code=404, detail="Candidate not found")
        
    # In a real app we'd call OpenAI API here.
    # Generating mock intelligent questions based on missing skills.
    questions = [
        f"Can you walk us through your most recent project and your role in it?",
        f"We noticed you have experience with {cand.skills.split(',')[0] if cand.skills else 'certain technologies'}. How would you optimize its performance?"
    ]
    
    missing = [s for s in cand.missing_skills.split(',') if s]
    if missing:
        questions.append(f"We see {missing[0]} is required for this role but not prominent on your resume. How quickly can you adapt to new tools?")
        
    return {"questions": questions}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

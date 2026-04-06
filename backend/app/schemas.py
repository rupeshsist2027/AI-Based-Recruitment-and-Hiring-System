from pydantic import BaseModel
from typing import List, Optional

class JobDescriptionCreate(BaseModel):
    title: str
    description: str
    required_skills: str

class JobDescriptionResponse(JobDescriptionCreate):
    id: int
    class Config:
        orm_mode = True
        from_attributes = True

class CandidateBase(BaseModel):
    name: str
    email: Optional[str] = None
    skills: str
    experience: str
    education: str
    match_score: float
    experience_match: str
    missing_skills: str
    recommendation: str
    ai_summary: str

class CandidateCreate(CandidateBase):
    job_id: int
    resume_text: str

class CandidateResponse(CandidateBase):
    id: int
    job_id: int
    class Config:
        orm_mode = True
        from_attributes = True

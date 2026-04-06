from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base

class JobDescription(Base):
    __tablename__ = "job_descriptions"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    required_skills = Column(String)  # Comma separated
    created_at = Column(TIMESTAMP, server_default=func.now())

    candidates = relationship("Candidate", back_populates="job")

class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("job_descriptions.id"))
    name = Column(String, index=True)
    email = Column(String, index=True)
    skills = Column(String)  # Comma separated
    experience = Column(Text)
    education = Column(Text)
    match_score = Column(Float)
    experience_match = Column(String)
    missing_skills = Column(String)
    recommendation = Column(String) # Select / Reject / Review
    ai_summary = Column(Text)
    resume_text = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.now())

    job = relationship("JobDescription", back_populates="candidates")

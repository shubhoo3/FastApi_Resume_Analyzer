from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from database import Base

class Analysis(Base):
    __tablename__ = "analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=True)
    email = Column(String(255), nullable=True)
    phone = Column(String(50), nullable=True)
    links = Column(JSON, nullable=True, default=list)
    summary = Column(Text, nullable=True)
    experience = Column(JSON, nullable=True, default=list)
    education = Column(JSON, nullable=True, default=list)
    projects = Column(JSON, nullable=True, default=list)
    certifications = Column(JSON, nullable=True, default=list)
    technical_skills = Column(JSON, nullable=True, default=list)
    soft_skills = Column(JSON, nullable=True, default=list)
    rating = Column(Integer, nullable=True)
    improvement_areas = Column(Text, nullable=True)
    suggested_skills = Column(JSON, nullable=True, default=list)
    original_filename = Column(String(255), nullable=True)
    raw_text = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def to_dict(self):
        """Convert model instance to dictionary"""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "links": self.links or [],
            "summary": self.summary,
            "experience": self.experience or [],
            "education": self.education or [],
            "projects": self.projects or [],
            "certifications": self.certifications or [],
            "technical_skills": self.technical_skills or [],
            "soft_skills": self.soft_skills or [],
            "rating": self.rating,
            "improvement_areas": self.improvement_areas,
            "suggested_skills": self.suggested_skills or [],
            "original_filename": self.original_filename,
            "raw_text": self.raw_text,
            "created_at": self.created_at
        }

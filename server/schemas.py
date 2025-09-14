from pydantic import BaseModel
from typing import List, Optional, Any, Union
from datetime import datetime

class PersonalDetails(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    links: List[str] = []

class Experience(BaseModel):
    company: Optional[str] = None
    title: Optional[str] = None
    startDate: Optional[str] = None
    endDate: Optional[str] = None
    description: Optional[str] = None

class Education(BaseModel):
    institution: Optional[str] = None
    degree: Optional[str] = None
    startDate: Optional[str] = None
    endDate: Optional[str] = None

class Project(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    tech: List[str] = []

class Certification(BaseModel):
    name: Optional[str] = None
    issuer: Optional[str] = None
    date: Optional[str] = None

class ResumeContent(BaseModel):
    summary: Optional[str] = None
    experience: List[Experience] = []
    education: List[Education] = []
    projects: List[Project] = []
    certifications: List[Certification] = []

class Skills(BaseModel):
    technical: List[str] = []
    soft: List[str] = []

class Feedback(BaseModel):
    rating: Optional[int] = None
    improvementAreas: Optional[str] = None
    suggestedSkills: List[str] = []

class AnalysisData(BaseModel):
    id: Optional[int] = None
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    links: List[str] = []
    summary: Optional[str] = None
    experience: List[dict] = []
    education: List[dict] = []
    projects: List[dict] = []
    certifications: List[dict] = []
    technical_skills: List[str] = []
    soft_skills: List[str] = []
    rating: Optional[int] = None
    improvement_areas: Optional[str] = None
    suggested_skills: List[str] = []
    original_filename: Optional[str] = None
    raw_text: Optional[str] = None
    created_at: Optional[datetime] = None

class AnalysisResponse(BaseModel):
    analysis: AnalysisData

class AnalysisListItem(BaseModel):
    id: int
    name: Optional[str] = None
    email: Optional[str] = None
    original_filename: Optional[str] = None
    created_at: Optional[datetime] = None

class AnalysisListResponse(BaseModel):
    items: List[AnalysisListItem]

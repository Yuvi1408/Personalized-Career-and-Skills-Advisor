from pydantic import BaseModel, EmailStr
from typing import List, Optional

class ResumeParseRequest(BaseModel):
    content: str  

class ResumeParseResponse(BaseModel):
    name: str
    email: str
    phone: str
    skills: List[str]

class ResumeImproveResponse(BaseModel):
    suggestions: List[str]

class CareerRequest(BaseModel):
    skills: List[str]
    interests: Optional[List[str]] = []

class CareerResponse(BaseModel):
    careers: List[str]

class SkillGapResponse(BaseModel):
    career: str
    missing_skills: List[str]

class JobRecommendationRequest(BaseModel):
    career: str

class Job(BaseModel):
    title: str
    company: str

class JobRecommendationResponse(BaseModel):
    jobs: List[Job]

class ChatRequest(BaseModel):
    message: str
    language: str = "en"

class ChatResponse(BaseModel):
    reply: str

class InterviewRequest(BaseModel):
    question: str
    answer: str

class InterviewResponse(BaseModel):
    feedback: str

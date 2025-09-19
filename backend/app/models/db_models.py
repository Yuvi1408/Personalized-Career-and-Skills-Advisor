from typing import List
from pydantic import BaseModel, EmailStr

class UserProfile(BaseModel):
    user_id: str
    name: str
    email: EmailStr
    phone: str
    skills: List[str] = []
    interests: List[str] = []

class ResumeRecord(BaseModel):
    user_id: str
    parsed_data: dict
    suggestions: List[str]

class JobRecord(BaseModel):
    career: str
    job_title: str
    company: str

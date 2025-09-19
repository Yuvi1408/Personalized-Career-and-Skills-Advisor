from fastapi import APIRouter
from pydantic import BaseModel
from app.services.skill_engine import analyze_skills
from app.services.ai_client import recommend_career_path

router = APIRouter()

class CareerInput(BaseModel):
    skills: list[str]
    interests: list[str]

@router.post("/recommend")
async def recommend_career(data: CareerInput):
    skill_gaps = analyze_skills(data.skills, data.interests)
    career_paths = recommend_career_path(data.skills, data.interests)
    return {
        "career_paths": career_paths,
        "skill_gaps": skill_gaps
    }

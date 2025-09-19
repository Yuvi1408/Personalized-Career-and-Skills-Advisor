from fastapi import APIRouter
from app.services.job_ingest import get_job_recommendations

router = APIRouter()

@router.get("/recommend/{career}")
async def recommend_jobs(career: str):
    jobs = get_job_recommendations(career)
    return {"career": career, "recommended_jobs": jobs}

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, resume, career, jobs, chatbot, mock_interview

app = FastAPI(
    title="AI Career Advisor",
    description="Personalized Career and Skills Advisor using GenAI",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(resume.router, prefix="/resume", tags=["Resume Parsing & Improvement"])
app.include_router(career.router, prefix="/career", tags=["Career Guidance"])
app.include_router(jobs.router, prefix="/jobs", tags=["Job Recommendations"])
app.include_router(chatbot.router, prefix="/chatbot", tags=["AI Chatbot"])
app.include_router(mock_interview.router, prefix="/mock", tags=["Mock Interview"])

@app.get("/")
async def root():
    return {"message": "AI Career Advisor Backend Running"}

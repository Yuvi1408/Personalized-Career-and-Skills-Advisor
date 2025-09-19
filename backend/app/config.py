import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = "AI Career Advisor"
    VERSION: str = "1.0.0"
    FIRESTORE_PROJECT_ID: str = os.getenv("FIRESTORE_PROJECT_ID", "career-advisor-project")
    BIGQUERY_PROJECT_ID: str = os.getenv("BIGQUERY_PROJECT_ID", "career-advisor-project")
    GEMINI_MODEL: str = "gemini-1.5-flash"

settings = Settings()

from fastapi import APIRouter, UploadFile, File
from app.services.docai_client import parse_resume
from app.services.resume_improver import improve_resume

router = APIRouter()

@router.post("/parse")
async def parse_resume_endpoint(file: UploadFile = File(...)):
    content = await file.read()
    parsed = parse_resume(content)
    return {"parsed_resume": parsed}

@router.post("/improve")
async def improve_resume_endpoint(file: UploadFile = File(...)):
    content = await file.read()
    parsed = parse_resume(content)
    suggestions = improve_resume(parsed)
    return {"parsed_resume": parsed, "suggestions": suggestions}

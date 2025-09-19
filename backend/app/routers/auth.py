from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class User(BaseModel):
    email: str
    password: str

# Dummy in-memory storage
users = {}

@router.post("/register")
async def register(user: User):
    if user.email in users:
        raise HTTPException(status_code=400, detail="User already exists")
    users[user.email] = user.password
    return {"message": "User registered successfully"}

@router.post("/login")
async def login(user: User):
    if user.email not in users or users[user.email] != user.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": "Login successful", "token": f"dummy-token-for-{user.email}"}

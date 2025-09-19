from fastapi import Depends, HTTPException
from app.db.firestore_client import get_firestore_client

def get_db():
    db = get_firestore_client()
    if not db:
        raise HTTPException(status_code=500, detail="Database connection failed")
    return db

"""
Mock Firestore client.
If you want, later you can replace this with `google-cloud-firestore`.
"""

fake_firestore = {
    "users": {},
    "resumes": {},
}

def save_user(user_id: str, data: dict):
    fake_firestore["users"][user_id] = data
    return True

def get_user(user_id: str):
    return fake_firestore["users"].get(user_id)

def save_resume(user_id: str, resume_data: dict):
    fake_firestore["resumes"][user_id] = resume_data
    return True

def get_resume(user_id: str):
    return fake_firestore["resumes"].get(user_id)

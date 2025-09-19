import re

def parse_resume(content: bytes) -> dict:
    """
    Very basic resume parsing mock.
    """
    text = content.decode("utf-8", errors="ignore")
    name = re.findall(r"Name[:\s]+([A-Za-z ]+)", text)
    email = re.findall(r"[a-zA-Z0-9+_.-]+@[a-zA-Z0-9.-]+", text)
    phone = re.findall(r"\+?\d{10,13}", text)

    skills = []
    if "python" in text.lower():
        skills.append("Python")
    if "java" in text.lower():
        skills.append("Java")
    if "sql" in text.lower():
        skills.append("SQL")

    return {
        "name": name[0] if name else "Unknown",
        "email": email[0] if email else "Not found",
        "phone": phone[0] if phone else "Not found",
        "skills": skills
    }

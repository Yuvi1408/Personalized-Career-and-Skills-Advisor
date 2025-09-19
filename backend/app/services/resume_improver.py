def improve_resume(parsed_resume: dict) -> list[str]:
    """
    Provide resume improvement suggestions.
    """
    suggestions = []
    if parsed_resume.get("phone") == "Not found":
        suggestions.append("Add a professional phone number.")
    if parsed_resume.get("email") == "Not found":
        suggestions.append("Include a valid email address.")
    if not parsed_resume.get("skills"):
        suggestions.append("List at least 3 technical or soft skills.")
    if parsed_resume.get("name") == "Unknown":
        suggestions.append("Ensure your full name is at the top of the resume.")
    return suggestions

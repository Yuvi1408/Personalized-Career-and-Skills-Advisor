def analyze_skills(skills: list[str], interests: list[str]) -> dict:
    """
    Find missing skills for career growth.
    """
    required_skills = {
        "Software Developer": ["Python", "Git", "SQL", "Problem Solving"],
        "Data Scientist": ["Python", "Statistics", "Machine Learning"],
        "Project Manager": ["Leadership", "Communication", "Planning"]
    }

    suggestions = {}
    for career, req in required_skills.items():
        missing = [s for s in req if s.lower() not in [x.lower() for x in skills]]
        if missing:
            suggestions[career] = missing

    return suggestions

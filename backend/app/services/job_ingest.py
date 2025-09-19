jobs_data = {
    "Software Developer": [
        {"title": "Python Developer", "company": "TCS"},
        {"title": "Full Stack Engineer", "company": "Infosys"}
    ],
    "Data Scientist": [
        {"title": "ML Engineer", "company": "Google"},
        {"title": "Data Analyst", "company": "Accenture"}
    ],
    "Project Manager": [
        {"title": "IT Project Manager", "company": "Wipro"}
    ]
}

def get_job_recommendations(career: str):
    return jobs_data.get(career, [{"title": "Graduate Trainee", "company": "Generic Corp"}])

"""
Mock BigQuery client.
If you want, later you can replace this with `google-cloud-bigquery`.
"""

job_logs = []

def log_job_recommendation(user_id: str, career: str, jobs: list[dict]):
    job_logs.append({
        "user_id": user_id,
        "career": career,
        "jobs": jobs
    })
    return True

def get_all_logs():
    return job_logs

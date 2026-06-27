from app.analyzer import analyze_resume

resume = """
Python Developer

Skills

Python
Docker
FastAPI
AWS
PostgreSQL

Built REST APIs using FastAPI.
"""

job = """
We are looking for a Machine Learning Engineer.

Required Skills

Python
Docker
TensorFlow
Kubernetes
AWS
"""

result = analyze_resume(
    resume,
    job
)

print(result)
from fastapi import FastAPI

from app.schemas import ResumeRequest
from app.analyzer import analyze_resume

app = FastAPI()

@app.post("/analyze")
def analyze(request: ResumeRequest):
    result=analyze_resume(request.resume, request.job_description)
    return result
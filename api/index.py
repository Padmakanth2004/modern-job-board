from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import os

app = FastAPI()

# Vercel looks for templates relative to the root or api folder
templates = Jinja2Templates(directory="templates")

# Mock Job Data for great UX presentation
MOCK_JOBS = [
    {
        "id": 1,
        "title": "Senior Python Engineer",
        "company": "TechCorp Global",
        "location": "Hyderabad (Hitech City)",
        "type": "Onsite",
        "salary": "₹18,00,000 - ₹25,00,000",
        "tags": ["Python", "FastAPI", "AWS"],
        "description": "Looking for a backend expert proficient in writing scalable Python microservices..."
    },
    {
        "id": 2,
        "title": "Full Stack Developer",
        "company": "InnovateLabs",
        "location": "Remote (India)",
        "type": "Remote",
        "salary": "₹12,00,000 - ₹16,00,000",
        "tags": ["Python", "React", "Tailwind"],
        "description": "Join our dynamic team building next-generation AI interfaces using Python backends..."
    }
]

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request, search: str = "", job_type: str = "") -> HTMLResponse:
    # Basic filtering logic for search and job type filters
    filtered_jobs = MOCK_JOBS
    if search:
        filtered_jobs = [j for j in filtered_jobs if search.lower() in j['title'].lower() or search.lower() in j['description'].lower()]
    if job_type:
        filtered_jobs = [j for j in filtered_jobs if j['type'].lower() == job_type.lower()]
        
    return templates.TemplateResponse(
        "index.html", 
        {"request": request, "jobs": filtered_jobs, "search": search, "job_type": job_type}
    )
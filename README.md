# Modern Job Board

A polished job board built with FastAPI, Jinja2 templates, and Tailwind CSS. It is designed to be deployed to Vercel with a simple CI/CD workflow using GitHub Actions.

## Features

- Responsive landing page for job listings
- FastAPI backend with a health check endpoint
- Vercel-ready deployment configuration
- GitHub Actions workflow for automated deployment

## Run locally

```bash
pip install -r requirements.txt
uvicorn api.index:app --reload
```

Then open http://127.0.0.1:8000/ in your browser.

## Deploy

1. Connect the repository to Vercel.
2. Add the required secrets to GitHub:
   - VERCEL_TOKEN
   - VERCEL_ORG_ID
   - VERCEL_PROJECT_ID
3. Push to the main branch to trigger deployment.

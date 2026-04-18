# Dockerized FastAPI Resume Analyzer API

A production-ready, beginner-friendly FastAPI backend that analyzes resumes from plain text or uploaded PDF files.

It extracts technical skills, estimates experience, detects education, calculates a resume score out of 100, and returns structured JSON suggestions for improvement.

## Features

- FastAPI backend with clean project structure
- Health check endpoint
- Analyze pasted resume text endpoint
- Analyze uploaded PDF resume endpoint
- Skill extraction using keyword matching
- Resume scoring out of 100
- Experience estimation with regex
- Education detection with regex
- Actionable suggestions for improvement
- Swagger API docs at `/docs`
- Dockerized deployment
- Basic pytest test suite

## Tech Stack

- Python 3.11+
- FastAPI
- Uvicorn
- Pydantic
- pdfplumber
- python-multipart
- Docker
- pytest

## Project Structure

```text
Dockerized FastAPI Resume Analyzer API/
├── app/
│   ├── main.py
│   ├── models/
│   │   └── schemas.py
│   ├── routers/
│   │   └── analyze.py
│   ├── services/
│   │   └── analyzer.py
│   └── utils/
│       └── pdf_parser.py
├── tests/
│   └── test_api.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## API Endpoints

### GET /health

Response:

```json
{
  "status": "ok"
}
```

### POST /analyze-text

Request body:

```json
{
  "text": "resume content here"
}
```

### POST /analyze-file

- Content-Type: `multipart/form-data`
- Field name: `file`
- Supported file type: PDF

### Response Example

```json
{
  "score": 82,
  "skills_found": ["Python", "Docker", "SQL"],
  "missing_recommended_skills": ["Kubernetes", "Linux"],
  "estimated_experience_years": 1,
  "education": ["B.Tech"],
  "suggestions": [
    "Add cloud technologies",
    "Quantify project impact",
    "Include GitHub links"
  ]
}
```

## Scoring Logic

Total score: 100

- Skills count: 40 points
- Education: 15 points
- Projects: 20 points
- Experience: 15 points
- Formatting/contact details: 10 points

## Skill Dictionary

- Python
- Java
- SQL
- Docker
- Kubernetes
- Linux
- Git
- FastAPI
- Flask
- AWS
- GCP
- Machine Learning
- TensorFlow
- PyTorch
- REST API
- DBMS
- Networking

## Run Locally

### 1. Create and activate virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the API server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Open Swagger docs

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Run Tests

```bash
pytest -q
```

## Docker Setup

### 1. Build Docker image

```bash
docker build -t fastapi-resume-analyzer .
```

### 2. Run Docker container

```bash
docker run --rm -p 8000:8000 fastapi-resume-analyzer
```

### 3. Verify health endpoint

```bash
curl http://localhost:8000/health
```

## Sample cURL Requests

### Analyze pasted text

```bash
curl -X POST "http://localhost:8000/analyze-text" \
  -H "Content-Type: application/json" \
  -d "{\"text\":\"Python developer with 2 years of experience in FastAPI, Docker, SQL. B.Tech graduate. Built 3 projects.\"}"
```

### Analyze uploaded PDF

```bash
curl -X POST "http://localhost:8000/analyze-file" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@resume.pdf;type=application/pdf"
```

## Screenshots

- Add screenshot of Swagger UI here
- Add screenshot of `/analyze-text` response here
- Add screenshot of `/analyze-file` response here

## Upload to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Dockerized FastAPI Resume Analyzer API"
git branch -M main
git remote add origin https://github.com/<your-username>/dockerized-fastapi-resume-analyzer-api.git
git push -u origin main
```

## Future AI/NLP Improvements

- Add spaCy for better entity extraction
- Add transformer embeddings for semantic skill matching
- Add job-description matching and ATS score
- Add section-level quality checks (summary, projects, experience)
- Add LLM-based rewrite suggestions for weak bullet points
- Add multilingual resume support

## License

MIT (recommended)

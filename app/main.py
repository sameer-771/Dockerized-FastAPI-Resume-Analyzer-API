from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.analyze import router as analyze_router

app = FastAPI(
    title="Dockerized FastAPI Resume Analyzer API",
    description=(
        "Analyze resume text or PDF files, extract skills, and return a structured score."
    ),
    version="1.0.0",
)

# Open CORS for local testing and easy frontend integration.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analyze_router)


@app.get("/", tags=["Meta"])
async def root() -> dict[str, str]:
    return {"message": "Resume Analyzer API is running. Visit /docs for Swagger UI."}

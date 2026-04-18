from pydantic import BaseModel, ConfigDict, Field


class HealthResponse(BaseModel):
    status: str = Field(..., examples=["ok"])


class AnalyzeTextRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Raw resume text to analyze.")


class ResumeAnalysisResponse(BaseModel):
    score: int = Field(..., ge=0, le=100)
    skills_found: list[str] = Field(default_factory=list)
    missing_recommended_skills: list[str] = Field(default_factory=list)
    estimated_experience_years: int = Field(..., ge=0)
    education: list[str] = Field(default_factory=list)
    suggestions: list[str] = Field(default_factory=list)

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "score": 82,
                "skills_found": ["Python", "Docker", "SQL"],
                "missing_recommended_skills": ["Kubernetes", "Linux"],
                "estimated_experience_years": 1,
                "education": ["B.Tech"],
                "suggestions": [
                    "Add cloud technologies",
                    "Quantify project impact",
                    "Include GitHub links",
                ],
            }
        }
    )

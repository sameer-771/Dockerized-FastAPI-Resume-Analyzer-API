from typing import Annotated

from fastapi import APIRouter, File, HTTPException, UploadFile, status

from app.models.schemas import AnalyzeTextRequest, HealthResponse, ResumeAnalysisResponse
from app.services.analyzer import analyze_resume_text
from app.utils.pdf_parser import extract_text_from_pdf

router = APIRouter(tags=["Resume Analyzer"])

MAX_PDF_SIZE_BYTES: int = 5 * 1024 * 1024


@router.get("/health", status_code=status.HTTP_200_OK)
async def health_check() -> HealthResponse:
    return HealthResponse(status="ok")


@router.post(
    "/analyze-text",
    status_code=status.HTTP_200_OK,
)
async def analyze_text(payload: AnalyzeTextRequest) -> ResumeAnalysisResponse:
    return analyze_resume_text(payload.text)


@router.post(
    "/analyze-file",
    status_code=status.HTTP_200_OK,
)
async def analyze_file(file: Annotated[UploadFile, File(...)]) -> ResumeAnalysisResponse:
    filename: str = (file.filename or "").lower()
    is_pdf_content_type: bool = file.content_type in {
        "application/pdf",
        "application/x-pdf",
        "application/octet-stream",
    }

    if not is_pdf_content_type and not filename.endswith(".pdf"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are supported.",
        )

    file_bytes: bytes = await file.read()
    if not file_bytes:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded file is empty.",
        )

    if len(file_bytes) > MAX_PDF_SIZE_BYTES:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail="File too large. Maximum allowed size is 5 MB.",
        )

    try:
        text: str = extract_text_from_pdf(file_bytes)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    return analyze_resume_text(text)

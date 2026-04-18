from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

SAMPLE_RESUME_TEXT: str = """
John Doe
Email: john@example.com
Phone: +91 9876543210
GitHub: https://github.com/johndoe
LinkedIn: https://linkedin.com/in/johndoe

Summary:
Python backend engineer with 2 years of experience building REST APIs.

Skills: Python, FastAPI, Docker, SQL, Git, Linux, AWS

Projects:
Built a resume parser API and improved response time by 35%.
Implemented CI/CD and deployed services on Docker.

Education:
B.Tech in Computer Science and Engineering
"""


def test_health_endpoint() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_analyze_text_endpoint_returns_structured_payload() -> None:
    response = client.post("/analyze-text", json={"text": SAMPLE_RESUME_TEXT})

    assert response.status_code == 200

    payload = response.json()
    assert 0 <= payload["score"] <= 100
    assert "Python" in payload["skills_found"]
    assert "Docker" in payload["skills_found"]
    assert isinstance(payload["missing_recommended_skills"], list)
    assert isinstance(payload["education"], list)
    assert isinstance(payload["suggestions"], list)


def test_analyze_text_endpoint_validates_empty_text() -> None:
    response = client.post("/analyze-text", json={"text": ""})

    assert response.status_code == 422


def test_analyze_file_rejects_non_pdf_uploads() -> None:
    response = client.post(
        "/analyze-file",
        files={"file": ("resume.txt", b"plain text", "text/plain")},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Only PDF files are supported."

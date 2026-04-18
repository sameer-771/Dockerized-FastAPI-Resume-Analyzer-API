import re
from collections.abc import Iterable

from app.models.schemas import ResumeAnalysisResponse

REST_API_SKILL: str = "REST API"

SKILL_DICTIONARY: tuple[str, ...] = (
    "Python",
    "Java",
    "SQL",
    "Docker",
    "Kubernetes",
    "Linux",
    "Git",
    "FastAPI",
    "Flask",
    "AWS",
    "GCP",
    "Machine Learning",
    "TensorFlow",
    "PyTorch",
    REST_API_SKILL,
    "DBMS",
    "Networking",
)

# Skills that are usually expected in backend or platform-focused resumes.
RECOMMENDED_SKILLS: tuple[str, ...] = (
    "Python",
    "SQL",
    "Git",
    "Docker",
    "Linux",
    REST_API_SKILL,
    "Kubernetes",
    "AWS",
)

PROJECT_SIGNAL_PATTERNS: tuple[str, ...] = (
    r"\bprojects?\b",
    r"\bdeveloped\b",
    r"\bimplemented\b",
    r"\bbuilt\b",
    r"\bdeployed\b",
    r"github\\.com",
    r"\bportfolio\b",
)

EDUCATION_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "B.Tech",
        re.compile(r"\b(b\.?\s*tech|bachelor(?:'s)?\s+of\s+technology)\b", re.IGNORECASE),
    ),
    ("B.E", re.compile(r"\b(b\.?\s*e|bachelor(?:'s)?\s+of\s+engineering)\b", re.IGNORECASE)),
    ("B.Sc", re.compile(r"\b(b\.?\s*sc|bachelor(?:'s)?\s+of\s+science)\b", re.IGNORECASE)),
    (
        "M.Tech",
        re.compile(r"\b(m\.?\s*tech|master(?:'s)?\s+of\s+technology)\b", re.IGNORECASE),
    ),
    ("M.E", re.compile(r"\b(m\.?\s*e|master(?:'s)?\s+of\s+engineering)\b", re.IGNORECASE)),
    ("M.Sc", re.compile(r"\b(m\.?\s*sc|master(?:'s)?\s+of\s+science)\b", re.IGNORECASE)),
    ("MBA", re.compile(r"\b(m\.?\s*b\.?\s*a|master\s+of\s+business\s+administration)\b", re.IGNORECASE)),
    ("PhD", re.compile(r"\b(ph\.?\s*d|doctorate|doctor\s+of\s+philosophy)\b", re.IGNORECASE)),
    ("Diploma", re.compile(r"\bdiploma\b", re.IGNORECASE)),
)

EXPERIENCE_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(
        r"(?P<value>\d+(?:\.\d+)?)\+?\s*(?P<unit>years?|yrs?|months?)\s+(?:of\s+)?experience",
        re.IGNORECASE,
    ),
    re.compile(
        r"experience\s*[:\-]?\s*(?P<value>\d+(?:\.\d+)?)\+?\s*(?P<unit>years?|yrs?|months?)",
        re.IGNORECASE,
    ),
    re.compile(
        r"(?P<value>\d+(?:\.\d+)?)\+?\s*(?P<unit>years?|yrs?|months?)\s+(?:in|as|with)",
        re.IGNORECASE,
    ),
)

EMAIL_PATTERN: re.Pattern[str] = re.compile(
    r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}\b"
)
PHONE_PATTERN: re.Pattern[str] = re.compile(
    r"\b\+?\d{1,3}[\s\-.]?\(?\d{3,5}\)?[\s\-.]?\d{3,5}[\s\-.]?\d{4}\b"
)
PROFILE_PATTERN: re.Pattern[str] = re.compile(
    r"(github\\.com|linkedin\\.com|portfolio)", re.IGNORECASE
)
METRIC_PATTERN: re.Pattern[str] = re.compile(
    r"\b(\d+%|\d+\+|increased|reduced|improved|saved|optimized)\b",
    re.IGNORECASE,
)


def _build_skill_patterns(skills: Iterable[str]) -> dict[str, re.Pattern[str]]:
    patterns: dict[str, re.Pattern[str]] = {}
    for skill in skills:
        escaped_skill: str = re.escape(skill).replace(r"\ ", r"\s+")
        patterns[skill] = re.compile(rf"\b{escaped_skill}\b", re.IGNORECASE)

    # Handle common aliases and alternate forms.
    patterns[REST_API_SKILL] = re.compile(
        r"\b(rest(?:ful)?\s*api(?:s)?)\b", re.IGNORECASE
    )
    patterns["Machine Learning"] = re.compile(r"\b(machine learning|ml)\b", re.IGNORECASE)
    patterns["DBMS"] = re.compile(
        r"\b(dbms|database\s+management\s+systems?)\b", re.IGNORECASE
    )
    patterns["GCP"] = re.compile(r"\b(gcp|google\s+cloud)\b", re.IGNORECASE)
    patterns["Networking"] = re.compile(
        r"\b(networking|tcp/ip|dns|osi)\b", re.IGNORECASE
    )
    return patterns


SKILL_PATTERNS: dict[str, re.Pattern[str]] = _build_skill_patterns(SKILL_DICTIONARY)


def normalize_text(text: str) -> str:
    """Collapse extra spaces so regex checks remain predictable."""
    return re.sub(r"\s+", " ", text).strip()


def extract_skills(text: str) -> list[str]:
    skills_found: list[str] = []
    for skill in SKILL_DICTIONARY:
        if SKILL_PATTERNS[skill].search(text):
            skills_found.append(skill)
    return skills_found


def detect_education(text: str) -> list[str]:
    education_found: list[str] = []
    for education_label, pattern in EDUCATION_PATTERNS:
        if pattern.search(text):
            education_found.append(education_label)
    return education_found


def estimate_experience_years(text: str) -> int:
    candidates: list[float] = []
    for pattern in EXPERIENCE_PATTERNS:
        for match in pattern.finditer(text):
            value: float = float(match.group("value"))
            unit: str = match.group("unit").lower()
            years: float = value / 12.0 if unit.startswith("month") else value
            candidates.append(years)

    if candidates:
        return max(0, int(max(candidates)))

    if re.search(r"\b(fresher|entry[-\s]?level|no\s+experience)\b", text, re.IGNORECASE):
        return 0

    return 0


def calculate_project_points(text: str) -> int:
    signal_count: int = sum(
        1 for pattern in PROJECT_SIGNAL_PATTERNS if re.search(pattern, text, re.IGNORECASE)
    )
    if signal_count >= 3:
        return 20
    if signal_count >= 1:
        return 10
    return 0


def calculate_experience_points(experience_years: int) -> int:
    if experience_years >= 5:
        return 15
    if experience_years >= 3:
        return 12
    if experience_years >= 1:
        return 8
    return 0


def calculate_formatting_points(text: str) -> int:
    points: int = 0
    if EMAIL_PATTERN.search(text):
        points += 4
    if PHONE_PATTERN.search(text):
        points += 3
    if PROFILE_PATTERN.search(text):
        points += 3
    return points


def get_missing_recommended_skills(skills_found: list[str]) -> list[str]:
    found_set: set[str] = set(skills_found)
    return [skill for skill in RECOMMENDED_SKILLS if skill not in found_set]


def calculate_score(
    text: str,
    skills_found: list[str],
    education_found: list[str],
    experience_years: int,
) -> tuple[int, int]:
    skills_points: int = min(40, len(skills_found) * 4)
    education_points: int = 15 if education_found else 0
    projects_points: int = calculate_project_points(text)
    experience_points: int = calculate_experience_points(experience_years)
    formatting_points: int = calculate_formatting_points(text)

    total_score: int = min(
        100,
        skills_points
        + education_points
        + projects_points
        + experience_points
        + formatting_points,
    )
    return total_score, projects_points


def generate_suggestions(
    text: str,
    skills_found: list[str],
    missing_recommended_skills: list[str],
    education_found: list[str],
    experience_years: int,
    project_points: int,
) -> list[str]:
    suggestions: list[str] = []

    if any(skill in missing_recommended_skills for skill in ("AWS", "GCP", "Kubernetes")):
        suggestions.append("Add cloud technologies")

    if project_points < 20:
        suggestions.append("Describe project impact and technologies in more detail")

    if not METRIC_PATTERN.search(text):
        suggestions.append("Quantify project impact")

    if not re.search(r"github\\.com", text, re.IGNORECASE):
        suggestions.append("Include GitHub links")

    if not education_found:
        suggestions.append("Add education details clearly")

    if len(skills_found) < 6:
        suggestions.append("Expand role-specific technical keywords")

    if experience_years == 0:
        suggestions.append("Highlight internships or open-source contributions")

    if not suggestions:
        suggestions.append("Tailor your resume keywords to each job description")

    return suggestions[:5]


def analyze_resume_text(text: str) -> ResumeAnalysisResponse:
    normalized_text: str = normalize_text(text)

    skills_found: list[str] = extract_skills(normalized_text)
    missing_recommended_skills: list[str] = get_missing_recommended_skills(skills_found)
    experience_years: int = estimate_experience_years(normalized_text)
    education_found: list[str] = detect_education(normalized_text)
    score, project_points = calculate_score(
        normalized_text,
        skills_found,
        education_found,
        experience_years,
    )
    suggestions: list[str] = generate_suggestions(
        normalized_text,
        skills_found,
        missing_recommended_skills,
        education_found,
        experience_years,
        project_points,
    )

    return ResumeAnalysisResponse(
        score=score,
        skills_found=skills_found,
        missing_recommended_skills=missing_recommended_skills,
        estimated_experience_years=experience_years,
        education=education_found,
        suggestions=suggestions,
    )

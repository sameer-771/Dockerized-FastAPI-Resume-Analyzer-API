import io

import pdfplumber


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract plain text from a PDF file represented as bytes."""
    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            page_text_chunks: list[str] = []
            for page in pdf.pages:
                extracted: str = page.extract_text() or ""
                if extracted.strip():
                    page_text_chunks.append(extracted)
    except Exception as exc:
        raise ValueError("Failed to read PDF content.") from exc

    full_text: str = "\n".join(page_text_chunks).strip()
    if not full_text:
        raise ValueError("PDF appears empty or text could not be extracted.")

    return full_text

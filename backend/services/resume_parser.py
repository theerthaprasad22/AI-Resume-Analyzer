from pathlib import Path
import pdfplumber
from PyPDF2 import PdfReader
from docx import Document

def extract_text_from_pdf(path: str) -> str:
    text = ""

    try:
        with pdfplumber.open(path) as pdf:
            for page in pdf.pages:
                text += (page.extract_text() or "") + "\n"

    except Exception:
        reader = PdfReader(path)

        for page in reader.pages:
            text += (page.extract_text() or "") + "\n"

    return text.strip()


def extract_text_from_docx(path: str) -> str:
    doc = Document(path)

    return "\n".join([p.text for p in doc.paragraphs]).strip()


def extract_resume_text(path: str) -> str:
    suffix = Path(path).suffix.lower()

    if suffix == ".pdf":
        return extract_text_from_pdf(path)

    if suffix == ".docx":
        return extract_text_from_docx(path)

    raise ValueError("Only PDF and DOCX files are supported")

from pypdf import PdfReader
from io import BytesIO


def extract_resume_text(pdf_file):
    """
    Extract text from uploaded PDF resume.
    """

    pdf_bytes = pdf_file.read()

    document = PdfReader(BytesIO(pdf_bytes))

    resume_text = ""

    for page in document.pages:
        resume_text += page.extract_text() or ""
        resume_text += "\n"

    return resume_text.lower()


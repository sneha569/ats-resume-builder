import fitz  # PyMuPDF
import docx2txt
import os
import tempfile

def extract_text(file):
    """
    Extracts text from an uploaded resume file (PDF or DOCX).
    Returns plain text for further analysis.
    """
    filename = file.filename.lower()

    # Create a temporary file to read safely
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        file.save(tmp.name)
        temp_path = tmp.name

    text = ""

    try:
        if filename.endswith(".pdf"):
            text = extract_from_pdf(temp_path)
        elif filename.endswith(".docx"):
            text = extract_from_docx(temp_path)
        else:
            raise ValueError("Unsupported file format. Please upload PDF or DOCX.")
    finally:
        os.remove(temp_path)  # cleanup temp file

    return text.strip()


def extract_from_pdf(path):
    """Extract text from a PDF file using PyMuPDF."""
    text = ""
    with fitz.open(path) as pdf:
        for page in pdf:
            text += page.get_text("text")
    return text


def extract_from_docx(path):
    """Extract text from a DOCX file using docx2txt."""
    return docx2txt.process(path)
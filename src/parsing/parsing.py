import io
from pathlib import Path
import fitz
from docx import Document

SUPPORTED = {".pdf", ".docx", ".txt"}

def extract_text(name: str, data: bytes) -> str:
    ext = Path(name).suffix.lower()
    if ext not in SUPPORTED:
        raise ValueError("unsupported format (use PDF, DOCX or TXT)")
    if ext == ".pdf":
        with fitz.open(stream=data, filetype="pdf") as pdf:
            text = "\n".join(page.get_text() for page in pdf)
    elif ext == ".docx":
        doc = Document(io.BytesIO(data))
        lines = [p.text for p in doc.paragraphs]
        lines += [" | ".join(c.text for c in r.cells) for t in doc.tables for r in t.rows]
        text = "\n".join(lines)
    else:
        text = data.decode("utf-8", errors="ignore")
    if not text.strip():
        raise ValueError("no readable text (scanned PDFs need OCR)")
    return text

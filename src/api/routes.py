from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from ..core.config import MAX_BYTES
from ..matching.matching import rank
from ..parsing.parsing import extract_text

router = APIRouter()

@router.post("/api/screen")
def screen(job_description: str = Form(...), top_n: int = Form(5, ge=1, le=100),
           resumes: list[UploadFile] = File(...)):
    if not job_description.strip():
        raise HTTPException(400, "Paste a job description first.")
    texts, skipped = {}, []
    for i, f in enumerate(resumes):
        name = f.filename or f"resume_{i + 1}"
        if name in texts:
            name = f"{i + 1}_{name}"
        try:
            data = f.file.read(MAX_BYTES + 1)
            if len(data) > MAX_BYTES:
                raise ValueError("file is over 5 MB")
            texts[name] = extract_text(f.filename or "", data)
        except Exception as e:
            skipped.append(f"{name}: {e}")
    if not texts:
        raise HTTPException(400, "No readable resumes. " + "; ".join(skipped))
    return {"results": rank(job_description, texts, top_n), "skipped": skipped}

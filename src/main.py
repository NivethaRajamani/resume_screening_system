from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from .api.routes import router

UI = Path(__file__).resolve().parent.parent / "ui"

app = FastAPI(title="Resume Screening System")
app.include_router(router)
app.mount("/ui", StaticFiles(directory=UI), name="ui")

@app.get("/")
def home():
    return FileResponse(UI / "index.html")

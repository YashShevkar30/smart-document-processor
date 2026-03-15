"""FastAPI application for document processing."""
import os, shutil, uuid
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from src.pipeline import DocumentPipeline
from src.config import settings

app = FastAPI(title="Smart Document Processor API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

pipeline = DocumentPipeline()
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

@app.post("/api/v1/process")
async def process_document(file: UploadFile = File(...)):
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in settings.SUPPORTED_FORMATS:
        raise HTTPException(400, f"Unsupported format: {ext}")
    save_path = os.path.join(settings.UPLOAD_DIR, f"{uuid.uuid4()}{ext}")
    with open(save_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    try:
        result = pipeline.process(save_path)
        return result
    finally:
        os.remove(save_path)

@app.get("/health")
async def health():
    return {"status": "healthy", "supported_formats": list(settings.SUPPORTED_FORMATS)}

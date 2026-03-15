import os
from dataclasses import dataclass

@dataclass
class Settings:
    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", "uploads")
    TESSERACT_CMD: str = os.getenv("TESSERACT_CMD", "tesseract")
    DB_URL: str = os.getenv("DATABASE_URL", "sqlite:///documents.db")
    MAX_FILE_SIZE_MB: int = 50
    SUPPORTED_FORMATS: tuple = (".pdf", ".png", ".jpg", ".jpeg", ".tiff")

settings = Settings()

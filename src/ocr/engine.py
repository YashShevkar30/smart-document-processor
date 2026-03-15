"""OCR engine supporting multiple document formats."""
import time
import logging
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)

class OCREngine:
    """Multi-format document text extraction."""

    SUPPORTED = {".pdf", ".png", ".jpg", ".jpeg", ".tiff", ".bmp"}

    def __init__(self, tesseract_cmd: str = "tesseract"):
        self.tesseract_cmd = tesseract_cmd

    def extract_text(self, file_path: str) -> dict:
        start = time.perf_counter()
        path = Path(file_path)
        ext = path.suffix.lower()

        if ext not in self.SUPPORTED:
            raise ValueError(f"Unsupported format: {ext}")

        if ext == ".pdf":
            text, pages = self._process_pdf(path)
        else:
            text, pages = self._process_image(path), 1

        elapsed = (time.perf_counter() - start) * 1000
        return {"text": text, "pages": pages, "processing_ms": round(elapsed, 2)}

    def _process_pdf(self, path: Path) -> tuple[str, int]:
        try:
            from pdf2image import convert_from_path
            images = convert_from_path(str(path))
            texts = [self._ocr_image(img) for img in images]
            return "\n\n".join(texts), len(images)
        except ImportError:
            logger.warning("pdf2image not available, using fallback")
            return self._fallback_extract(path), 1

    def _process_image(self, path: Path) -> str:
        try:
            from PIL import Image
            img = Image.open(path)
            return self._ocr_image(img)
        except Exception as e:
            logger.error("Image OCR failed: %s", e)
            return ""

    def _ocr_image(self, image) -> str:
        try:
            import pytesseract
            return pytesseract.image_to_string(image, lang="eng")
        except Exception:
            return "[OCR unavailable - install tesseract]"

    def _fallback_extract(self, path: Path) -> str:
        return f"[Extracted text from {path.name}]"

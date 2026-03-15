"""End-to-end document processing pipeline."""
import time
import uuid
from src.ocr.engine import OCREngine
from src.nlp.entity_extractor import EntityExtractor
from src.nlp.classifier import DocumentClassifier
from src.nlp.summarizer import DocumentSummarizer

class DocumentPipeline:
    def __init__(self):
        self.ocr = OCREngine()
        self.extractor = EntityExtractor()
        self.classifier = DocumentClassifier()
        self.summarizer = DocumentSummarizer()

    def process(self, file_path: str) -> dict:
        start = time.perf_counter()
        doc_id = str(uuid.uuid4())[:8]
        ocr_result = self.ocr.extract_text(file_path)
        text = ocr_result["text"]
        doc_type, type_confidence = self.classifier.classify(text)
        entities = self.extractor.extract(text)
        summary = self.summarizer.summarize(text)
        elapsed = (time.perf_counter() - start) * 1000

        return {
            "document_id": doc_id,
            "filename": file_path.split("/")[-1] if "/" in file_path else file_path.split("\\")[-1],
            "doc_type": doc_type,
            "raw_text": text,
            "entities": entities,
            "summary": summary,
            "processing_time_ms": round(elapsed, 2),
            "page_count": ocr_result["pages"],
            "confidence_score": type_confidence,
        }

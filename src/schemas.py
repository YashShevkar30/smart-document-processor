from pydantic import BaseModel
from datetime import datetime
from enum import Enum
from typing import Optional

class DocType(str, Enum):
    INVOICE = "invoice"
    CONTRACT = "contract"
    RECEIPT = "receipt"
    FORM = "form"
    REPORT = "report"
    UNKNOWN = "unknown"

class DocumentUpload(BaseModel):
    filename: str
    doc_type: Optional[DocType] = None

class ExtractedEntity(BaseModel):
    entity_type: str
    value: str
    confidence: float
    location: Optional[str] = None

class ProcessingResult(BaseModel):
    document_id: str
    filename: str
    doc_type: DocType
    raw_text: str
    entities: list[ExtractedEntity]
    summary: str
    processing_time_ms: float
    page_count: int
    confidence_score: float

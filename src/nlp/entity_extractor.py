"""Named Entity Recognition for document fields."""
import re
from typing import Optional

class EntityExtractor:
    """Extract structured entities from document text."""

    PATTERNS = {
        "invoice_number": r"(?:Invoice|INV)[\s#:]*([A-Z0-9\-]+)",
        "date": r"(\d{1,2}[/\-]\d{1,2}[/\-]\d{2,4})",
        "amount": r"\$([\d,]+\.?\d{0,2})",
        "email": r"[\w.+-]+@[\w-]+\.[\w.]+",
        "phone": r"(?:\+?1[\s-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}",
        "company_name": r"(?:Company|From|Bill To|Vendor)[:\s]+([A-Z][A-Za-z\s&.,]+)",
        "tax_id": r"(?:EIN|Tax ID|TIN)[:\s]*([\d\-]+)",
        "po_number": r"(?:PO|Purchase Order)[\s#:]*([A-Z0-9\-]+)",
    }

    def extract(self, text: str) -> list[dict]:
        entities = []
        for entity_type, pattern in self.PATTERNS.items():
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                entities.append({
                    "entity_type": entity_type,
                    "value": match.strip(),
                    "confidence": self._confidence(entity_type, match),
                })
        return entities

    def _confidence(self, entity_type: str, value: str) -> float:
        high_confidence = {"email", "phone", "amount", "date"}
        if entity_type in high_confidence:
            return 0.95
        return 0.80

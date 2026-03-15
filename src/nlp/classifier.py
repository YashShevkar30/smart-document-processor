"""Document type classification."""
from collections import Counter

class DocumentClassifier:
    KEYWORDS = {
        "invoice": ["invoice", "bill", "amount due", "payment", "subtotal", "tax", "total"],
        "contract": ["agreement", "parties", "terms", "conditions", "whereas", "hereby"],
        "receipt": ["receipt", "paid", "transaction", "change", "cash", "card"],
        "form": ["form", "please fill", "applicant", "signature", "checkbox"],
        "report": ["report", "analysis", "findings", "conclusion", "summary", "quarterly"],
    }

    def classify(self, text: str) -> tuple[str, float]:
        text_lower = text.lower()
        scores = {}
        for doc_type, keywords in self.KEYWORDS.items():
            score = sum(text_lower.count(kw) for kw in keywords)
            scores[doc_type] = score
        if not scores or max(scores.values()) == 0:
            return "unknown", 0.0
        best = max(scores, key=scores.get)
        confidence = min(scores[best] / 10.0, 1.0)
        return best, round(confidence, 2)

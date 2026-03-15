import pytest
from src.nlp.entity_extractor import EntityExtractor
from src.nlp.classifier import DocumentClassifier
from src.nlp.summarizer import DocumentSummarizer

def test_extract_amounts():
    ext = EntityExtractor()
    text = "Total amount due: $1,250.00. Please pay by 01/15/2026."
    entities = ext.extract(text)
    amounts = [e for e in entities if e["entity_type"] == "amount"]
    assert len(amounts) >= 1
    assert "1,250.00" in amounts[0]["value"]

def test_extract_emails():
    ext = EntityExtractor()
    entities = ext.extract("Contact us at billing@company.com")
    emails = [e for e in entities if e["entity_type"] == "email"]
    assert len(emails) == 1

def test_classify_invoice():
    clf = DocumentClassifier()
    doc_type, conf = clf.classify("Invoice #12345. Amount due: $500. Payment terms: Net 30.")
    assert doc_type == "invoice"
    assert conf > 0

def test_summarizer():
    s = DocumentSummarizer()
    text = "The total amount due is five thousand dollars. Payment is due by January 15. The invoice was issued on December 1st."
    summary = s.summarize(text, max_sentences=2)
    assert len(summary) > 10

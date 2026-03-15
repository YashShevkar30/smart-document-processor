"""Document summarization using extractive methods."""

class DocumentSummarizer:
    def summarize(self, text: str, max_sentences: int = 3) -> str:
        sentences = [s.strip() for s in text.split(".") if len(s.strip()) > 20]
        if not sentences:
            return "No extractable summary."
        scored = []
        important_words = {"total", "amount", "date", "invoice", "contract", "payment",
                          "agreement", "due", "signed", "effective", "report", "findings"}
        for sent in sentences:
            score = sum(1 for w in sent.lower().split() if w in important_words)
            score += len(sent.split()) / 100
            scored.append((score, sent))
        scored.sort(reverse=True)
        top = [s for _, s in scored[:max_sentences]]
        return ". ".join(top) + "."

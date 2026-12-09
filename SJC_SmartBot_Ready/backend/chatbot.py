import re
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "documents"

STOP = {
    "what","when","where","which","who","whom","whose","how","many","much",
    "does","did","the","this","that","about","tell","give","please","are",
    "was","were","is","for","and","with","from","have","has","had","can",
    "could","would","should","you","your","their","they","there","in","on",
    "at","to","of","a","an","it","its","me","i","we","our","department"
}

SYNONYMS = {
    "hod": {"head", "hod"},
    "head": {"head", "hod"},
    "principal": {"principal"},
    "faculty": {"faculty", "staff", "professor", "assistant"},
    "staff": {"faculty", "staff", "professor", "assistant"},
}

def words(text):
    raw = set(re.findall(r"[a-zA-Z0-9]+", text.lower()))
    expanded = set()
    for word in raw:
        if word not in STOP and len(word) > 1:
            expanded.add(word)
            expanded.update(SYNONYMS.get(word, set()))
    return expanded

def load_chunks():
    chunks = []
    if not DOCS.exists():
        return chunks
    for pdf in DOCS.glob("*.pdf"):
        try:
            reader = PdfReader(str(pdf))
            for page_no, page in enumerate(reader.pages, 1):
                text = re.sub(r"\s+", " ", page.extract_text() or "").strip()
                if not text:
                    continue
                # Keep short sentence-sized passages, not entire PDF pages.
                sentences = re.split(r"(?<=[.!?])\s+", text)
                current = ""
                for sentence in sentences:
                    if len(current) + len(sentence) > 550 and current:
                        chunks.append({"text": current.strip(), "file": pdf.name, "page": page_no})
                        current = sentence
                    else:
                        current = (current + " " + sentence).strip()
                if current:
                    chunks.append({"text": current, "file": pdf.name, "page": page_no})
        except Exception as exc:
            print(f"Could not read {pdf.name}: {exc}")
    return chunks

def answer_question(question, language="en"):
    question = question.strip()
    if not question:
        return {"answer": "Please type a question.", "sources": []}

    query = words(question)
    if not query:
        return {
            "answer": "Please ask a specific question about the Computer Science Department.",
            "sources": []
        }

    chunks = load_chunks()
    ranked = []
    for item in chunks:
        content = words(item["text"])
        overlap = query & content
        if overlap:
            score = len(overlap) / max(len(query), 1)
            ranked.append((score, item))
    ranked.sort(key=lambda x: x[0], reverse=True)

    if not ranked or ranked[0][0] < 0.12:
        if language == "ta":
            msg = "மன்னிக்கவும். இந்தக் கேள்விக்கான சரிபார்க்கப்பட்ட தகவல் சேர்க்கப்பட்ட துறை PDF ஆவணங்களில் கிடைக்கவில்லை."
        else:
            msg = ("I couldn't find verified information for this question in the PDFs. "
                   "Please add the relevant official department PDF to the documents folder.")
        return {"answer": msg, "sources": []}

    # Return only the most relevant short passages.
    selected = []
    seen = set()
    for score, item in ranked[:4]:
        key = (item["file"], item["page"], item["text"])
        if key not in seen:
            selected.append(item)
            seen.add(key)
        if len(selected) == 3:
            break

    if language == "ta":
        intro = "சேர்க்கப்பட்ட துறை ஆவணங்களில் கிடைத்த தகவல்:"
    else:
        intro = "According to the department documents:"

    lines = [intro]
    sources = []
    for item in selected:
        lines.append("• " + item["text"])
        sources.append({"file": item["file"], "page": item["page"]})

    return {"answer": "\n\n".join(lines), "sources": sources}

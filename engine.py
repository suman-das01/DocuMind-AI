"""Local extractive retrieval with page-level provenance."""

import re
from io import BytesIO
from pypdf import PdfReader
from pypdf.errors import PdfReadError
from sklearn.feature_extraction.text import TfidfVectorizer


def read_pdf(upload):
    try:
        pdf = PdfReader(BytesIO(upload.read()))
        if pdf.is_encrypted or len(pdf.pages) > 40:
            raise ValueError("Use unlocked PDFs of at most 40 pages")
        pages = [page.extract_text() or "" for page in pdf.pages]
    except (PdfReadError, EOFError, OSError, KeyError, IndexError) as exc:
        raise ValueError("Unable to parse PDF") from exc
    return {"name": upload.filename, "pages": pages}


def passages(docs):
    if not isinstance(docs, list) or not 1 <= len(docs) <= 5:
        raise ValueError("Use one to five documents")
    count = 0
    for index, doc in enumerate(docs, 1):
        name = doc["name"].strip()
        if not name or not isinstance(doc["pages"], list) or len(doc["pages"]) > 40:
            raise ValueError("Each document needs a name and up to 40 pages")
        for page, text in enumerate(doc["pages"], 1):
            count += len(text)
            if count > 150000:
                raise ValueError("Combined text exceeds 150,000 characters")
            for section in re.split(r"(?<=[.!?।])\s+|\n\n+", text):
                words = section.split()
                for start in range(0, len(words), 65):
                    yield index, name, page, " ".join(words[start : start + 80])


def analyze(data):
    query = data["question"].strip()
    chunks = list(passages(data["documents"]))
    if not 2 <= len(query) <= 400 or not chunks:
        raise ValueError(
            "Supply a question and text-readable pages. Scans need OCR first."
        )
    vectorizer = TfidfVectorizer(
        analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True
    )
    matrix = vectorizer.fit_transform([p[-1] for p in chunks])
    scores = (matrix @ vectorizer.transform([query]).T).toarray().ravel()
    rows, seen = [], set()
    for i in scores.argsort()[::-1]:
        doc, name, page, text = chunks[i]
        if scores[i] < 0.13 or doc in seen:
            continue
        rows.append([f"[{doc}] {name}", page, round(float(scores[i]), 3), text])
        seen.add(doc)
    answer = (
        rows[0][-1] if rows else "Insufficient evidence. Try more specific keywords."
    )
    return {
        "metrics": {
            "Passages": len(chunks),
            "Sources found": len(rows),
            "Best match": rows[0][2] if rows else 0,
        },
        "columns": ["Document", "Page", "Similarity", "Original passage"],
        "rows": rows,
        "note": answer + (f" — {rows[0][0]}, p. {rows[0][1]}" if rows else ""),
    }

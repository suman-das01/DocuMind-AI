# Explain DocuMind-AI

## Walkthrough

1. Start with the question “Which page supports the answer?”
2. Open example.json. Explain which data the user supplies.
3. Trace the request from app.py into engine.py. Enter a question and up to five named page lists, or upload trusted text PDFs. Each document can have 40 pages, with 150,000 characters combined and 5 MB per request. Character n-gram TF-IDF ranks overlapping passages. Each document contributes its best passage above a 0.13 cosine threshold.
4. Demonstrate one change. The example compares 14-day and 30-day return windows. Check page numbers before trusting the highest match. Try a question about an unrelated topic.
5. Run python -m unittest -v and explain one boundary case from test_app.py.

## Design trade-off

Why quote the page? Extractive answers preserve the source wording. Similarity cannot resolve contradictions or determine the latest policy. There is no LLM or OCR. Bengali retrieval depends on extractable Unicode text.

## Next experiment

Build a labeled question set with page references. Measure top-page accuracy and false answers on unanswerable questions before adding an LLM.

## Practice in Bengali

প্রথমে নিজের ভাষায় সমস্যাটা বলো। তারপর একটি input বদলে output কীভাবে বদলাবে অনুমান করো। ফলাফল দেখে ব্যাখ্যা করো। কোন অংশ নিজে যাচাই করেছ আর কোন অংশে AI-এর সাহায্য নিয়েছ সেটাও বলো।

# DocuMind-AI

**Which page supports the answer?** Ask a question across documents and inspect the original passages.

Python 3.12 · Flask · Local interactive demo · JSON export

## Try it

The example compares 14-day and 30-day return windows. Check page numbers before trusting the highest match. Try a question about an unrelated topic.

```sh
python -m venv .venv
# Windows PowerShell activation is .venv\Scripts\Activate.ps1
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```

Open [the dashboard](http://127.0.0.1:8104/). Use Reset example to return to the demonstration data. No API key is required.

## How it works

```mermaid
flowchart TD
    A["Text or PDF"] --> B["Flask input checks"]
    B --> C["Passage retrieval"]
    C --> D["Cited answer"]
    D --> E["Dashboard and JSON export"]
```

Enter a question and up to five named page lists, or upload trusted text PDFs. Each document can have 40 pages, with 150,000 characters combined and 5 MB per request. Character n-gram TF-IDF ranks overlapping passages. Each document contributes its best passage above a 0.13 cosine threshold.

## API

With the app running, send the supplied sample from a second terminal in the project folder.

```sh
curl -H "Content-Type: application/json" --data-binary @example.json http://127.0.0.1:8104/api/analyze
```

The response includes metrics, columns, rows and a note. Invalid fields return HTTP 400. The request limit is 5 MB. Use trusted examples locally. The service has no authentication.

## Container

```sh
docker build -t documind-ai .
docker run --rm -p 127.0.0.1:8104:8104 documind-ai
```

The GitHub Actions workflow runs unit tests and builds the container on push and pull requests. It does not publish an image.

## Scope and credits

Why quote the page? Extractive answers preserve the source wording. Similarity cannot resolve contradictions or determine the latest policy. There is no LLM or OCR. Bengali retrieval depends on extractable Unicode text.

[Interview notes](INTERVIEW.md) · [Example input](example.json) · [Related work](https://github.com/vibrantlabsai/ragas)

Original educational implementation developed with AI assistance. The linked project is background reading. The runtime dependencies are listed in requirements.txt. Example data is fictional.

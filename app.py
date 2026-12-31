import json
from pathlib import Path
from flask import Flask, request, render_template, jsonify
from engine import analyze, read_pdf

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024
app.json.sort_keys = False
sample = json.loads(
    Path(__file__).with_name("example.json").read_text(encoding="utf-8")
)


@app.get("/")
def home():
    return render_template("index.html", sample=sample)


@app.post("/api/analyze")
def run():
    try:
        data = (
            request.get_json()
            if request.is_json
            else json.loads(request.form["payload"])
        )
        if not isinstance(data, dict):
            raise ValueError("Send a JSON object")
        files = request.files.getlist("files")
        if len(files) > 5:
            raise ValueError("Maximum of five PDFs")
        if files:
            data["documents"] = [read_pdf(upload) for upload in files]
        return jsonify(analyze(data))
    except (KeyError, ValueError, TypeError, AttributeError, OverflowError) as exc:
        message = (
            str(exc)
            if isinstance(exc, ValueError)
            else "Check fields and data types against the example"
        )
        return jsonify(error=message[:180]), 400


@app.errorhandler(413)
def too_large(error):
    return jsonify(error="Maximum request size is 5 MB"), 413


if __name__ == "__main__":
    app.run(port=8104)

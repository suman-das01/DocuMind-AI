import json
import unittest
from app import app, sample
from engine import analyze


class Tests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        self.assertIn(b"DocuMind-AI", self.client.get("/").data)

    def test_example(self):
        response = self.client.post("/api/analyze", json=sample)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json["rows"])

    def test_missing_fields(self):
        self.assertEqual(self.client.post("/api/analyze", json={}).status_code, 400)

    def test_browser_payload(self):
        response = self.client.post(
            "/api/analyze", data={"payload": json.dumps(sample)}
        )
        self.assertEqual(response.json, analyze(sample))

    def test_page(self):
        rows = analyze(sample)["rows"]
        self.assertEqual(len(rows), 2)
        self.assertEqual(next(r[1] for r in rows if "2025" in r[0]), 2)

    def test_abstain(self):
        self.assertFalse(analyze(dict(sample, question="xyzxyzxyz"))["rows"])

    def test_invalid_pdf(self):
        import io

        response = self.client.post(
            "/api/analyze",
            data={
                "payload": json.dumps(sample),
                "files": (io.BytesIO(b"invalid"), "bad.pdf"),
            },
        )
        self.assertEqual(response.status_code, 400)

    def test_bengali(self):
        result = analyze(
            {
                "question": "পরীক্ষা কবে",
                "documents": [
                    {
                        "name": "Notice",
                        "pages": ["পরীক্ষা কবে হবে তা সোমবার জানানো হবে।"],
                    }
                ],
            }
        )
        self.assertEqual(result["rows"][0][1], 1)

"""API dan demo deteksi berita hoaks Bahasa Indonesia (Flask)."""
import sys
from pathlib import Path
from flask import Flask, jsonify, request

sys.path.insert(0, str(Path(__file__).parent / "src"))
from infer import predict_texts

app = Flask(__name__)


def _run(text):
    return predict_texts([text])[0]


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/predict", methods=["GET", "POST"])
def predict():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        text = data.get("teks") or data.get("text") or ""
    else:
        text = request.args.get("teks", "")
    if not text.strip():
        return jsonify({"error": "teks wajib diisi"}), 400
    return jsonify(_run(text))


if __name__ == "__main__":
    samples = ["SEBARKAN!!! obat ini ampuh 100% menyembuhkan segala penyakit, katanya!",
               "Menurut data BPS, tingkat pengangguran terbuka Februari 2024 turun menjadi 4,82 persen."]
    for r in map(_run, samples):
        print(r["label"], r["prob_hoaks"], "|", r["text"][:60])

"""Inferensi deteksi hoaks dari teks berita baru."""
from pathlib import Path
import joblib
from text_cleaner import extract_signals

ROOT = Path(__file__).resolve().parents[1]
_MODEL = None


def load_model(path=ROOT / "models/tfidf_lr.joblib"):
    global _MODEL
    if _MODEL is None:
        _MODEL = joblib.load(path)
    return _MODEL


def predict_texts(texts, model=None):
    bundle = model or load_model()
    pipe, labels = bundle["pipeline"], bundle["labels"]
    proba = pipe.predict_proba(texts)[:, 1]
    out = []
    for text, p in zip(texts, proba):
        out.append({"text": text, "label": labels[int(p >= 0.5)], "prob_hoaks": round(float(p), 4),
                    "sinyal": extract_signals(text)})
    return out


if __name__ == "__main__":
    samples = [
        "AWAS!!! SEBARKAN SEBELUM DIHAPUS, katanya vaksin mengandung chip 5G!",
        "Berdasarkan siaran pers Kementerian Keuangan, realisasi APBN 2024 tercatat sesuai target.",
        "VIRAL!! menurut info yang beredar, besok akan ada gempa besar 9 SR di Jakarta, bagikan ke semua grup!!",
    ]
    for r in predict_texts(samples):
        print(f"[{r['label']}] p_hoaks={r['prob_hoaks']:.3f} | {r['text'][:70]}")

"""Latih model deteksi hoaks: TF-IDF (word 1-2 gram) + Regresi Logistik."""
import json
from pathlib import Path
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from text_cleaner import clean_text

ROOT = Path(__file__).resolve().parents[1]
LABELS = {0: "Valid", 1: "Hoaks"}


def build_pipeline():
    return Pipeline([
        ("tfidf", TfidfVectorizer(preprocessor=clean_text, ngram_range=(1, 2), min_df=2, sublinear_tf=True, max_features=8000)),
        ("clf", LogisticRegression(max_iter=1000, C=5.0, class_weight="balanced")),
    ])


def train(test_size=0.2, seed=42):
    df = pd.read_csv(ROOT / "data/berita_hoaks_id.csv")
    Xtr, Xte, ytr, yte = train_test_split(df["text"], df["label"], test_size=test_size, random_state=seed, stratify=df["label"])
    pipe = build_pipeline().fit(Xtr, ytr)
    pred = pipe.predict(Xte)
    metrics = {"accuracy": round(float(accuracy_score(yte, pred)), 4),
               "confusion_matrix": confusion_matrix(yte, pred).tolist(),
               "report": classification_report(yte, pred, target_names=["Valid", "Hoaks"], output_dict=True),
               "n_train": int(len(Xtr)), "n_test": int(len(Xte))}
    (ROOT / "models").mkdir(exist_ok=True)
    joblib.dump({"pipeline": pipe, "labels": LABELS}, ROOT / "models/tfidf_lr.joblib")
    (ROOT / "models/metrics.json").write_text(json.dumps(metrics, indent=2))
    return pipe, metrics


if __name__ == "__main__":
    pipe, metrics = train()
    print("akurasi:", metrics["accuracy"], "| confusion matrix:", metrics["confusion_matrix"])
    print(classification_report([0, 1], [0, 1], target_names=["Valid", "Hoaks"], zero_division=0) if False else "")
    print("contoh prediksi:", list(zip(["SEBARKAN!! pemerintah diam-diam menutupi virus baru", "Kementerian Kesehatan merilis data resmi imunisasi"],
                                        [LABELS[p] for p in pipe.predict(["SEBARKAN!! pemerintah diam-diam menutupi virus baru", "Kementerian Kesehatan merilis data resmi imunisasi"])])))

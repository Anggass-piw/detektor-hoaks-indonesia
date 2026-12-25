# detektor-hoaks-indonesia

Detektor berita hoaks Bahasa Indonesia: pembersih teks + sinyal gaya penulisan, klasifikasi TF-IDF + Regresi Logistik, inferensi, dan API Flask.

## Struktur Proyek

```
detektor-hoaks-indonesia/
├── .gitignore
├── app.py
├── requirements.txt
├── data/
│   ├── berita_hoaks_id.csv
├── models/
├── src/
│   ├── infer.py
│   ├── text_cleaner.py
│   ├── train_tfidf_lr.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/train_tfidf_lr.py
python src/infer.py
python app.py  # demo CLI; endpoint Flask: POST /predict {"teks": "..."}
```

Model tersimpan di `models/tfidf_lr.joblib`, metrik di `models/metrics.json`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

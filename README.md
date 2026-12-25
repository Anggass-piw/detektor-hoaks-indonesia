# detektor-hoaks-indonesia

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Digital%2C%20NLP%20%26%20Keamanan-A855F7?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Detektor berita hoaks Bahasa Indonesia: pembersih teks + sinyal gaya penulisan, klasifikasi TF-IDF + Regresi Logistik, inferensi, dan API Flask.

![Preview detektor-hoaks-indonesia](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).

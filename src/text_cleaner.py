"""Pembersih teks berita Bahasa Indonesia untuk klasifikasi hoaks."""
import re

STOPWORDS = set("""yang dan di ke dari untuk pada dengan atau ini itu adalah akan sudah telah juga oleh sebagai dalam tidak
ada bisa dapat karena agar supaya bahwa para kami kita saya anda mereka dia nya pun lah kah sebesar secara
tersebut bagi hingga sampai serta namun tetapi tapi jika kalau maka sudah belum masih sangat lebih paling""".split())


def normalize(text):
    t = str(text).lower()
    t = re.sub(r"https?://\S+|www\.\S+", " url ", t)
    t = re.sub(r"@\w+|#\w+", " ", t)
    t = re.sub(r"[^a-z\s]", " ", t)
    t = re.sub(r"\b(.)\1{2,}\b", r"\1\1", t)  # normalisasi huruf berulang (mis. "awasss" -> "awass")
    t = re.sub(r"\s+", " ", t).strip()
    return t


def tokenize(text, remove_stopwords=True):
    tokens = normalize(text).split()
    if remove_stopwords:
        tokens = [w for w in tokens if w not in STOPWORDS and len(w) > 1]
    return tokens


def clean_text(text, remove_stopwords=True):
    return " ".join(tokenize(text, remove_stopwords))


def extract_signals(text):
    """Sinyal gaya penulisan hoaks: huruf kapital berlebihan, tanda seru, ajakan sebarkan."""
    raw = str(text)
    words = re.findall(r"[A-Za-z]+", raw)
    caps_ratio = sum(1 for w in words if len(w) > 2 and w.isupper()) / max(len(words), 1)
    return {"caps_ratio": round(caps_ratio, 3), "exclamations": raw.count("!"),
            "has_spread_cta": int(any(k in raw.lower() for k in ["sebarkan", "bagikan", "viral", "share"])),
            "has_unverified_source": int(any(k in raw.lower() for k in ["katanya", "menurut info", "kata orang", "sumber terpercaya"]))}


if __name__ == "__main__":
    s = "AWAS!!! SEBARKAN SEKARANG, katanya air PDAM beracun!!"
    print(clean_text(s))
    print(extract_signals(s))

import pandas as pd
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "dataset_fiqh_haid.csv"

# PERBAIKAN: Mengubah sep menjadi "," dan menambahkan on_bad_lines="skip"
df = pd.read_csv(
    DATA_PATH,
    sep=",",  # Diubah dari ";" menjadi "," karena file kamu dipisahkan koma
    encoding="cp1252",  
    engine="python",
    encoding_errors="replace",
    on_bad_lines="skip"  # Supaya baris yang formatnya rusak otomatis dilewati tanpa bikin eror
)

df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

def clean_text(text):
    text = str(text).lower()
    text = text.replace("syara", "syara'")
    # Jika ingin mempertahankan tanda tanya/baca, bagian regex di bawah bisa disesuaikan
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

# PERBAIKAN: Memastikan nama kolom menggunakan huruf kecil semua agar cocok dengan df["pertanyaan"]
df.columns = df.columns.str.strip().str.lower()

if "pertanyaan" in df.columns:
    df["pertanyaan"] = df["pertanyaan"].apply(clean_text)
else:
    print("❌ Kolom 'Pertanyaan' tidak ditemukan! Periksa kembali header CSV kamu.")

df.to_csv(
    BASE_DIR / "data" / "dataset_haid_clean.csv",
    index=False,
    encoding="utf-8"
)

print("✅ dataset_clean.csv berhasil dibuat dengan aman!")
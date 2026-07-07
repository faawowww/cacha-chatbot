# Cacha AI · Panduan Deploy Chatbot ke Internet

Setelah deploy, chatbot Python kamu akan punya URL publik seperti:
`https://cacha-ai.streamlit.app`

URL itu nanti dimasukkan ke satu baris di `app.html` sehingga
halaman "Konsultasi AI" Cacha langsung menampilkan chatbot sungguhan.

---

## Bagian A — Struktur Folder Chatbot

Pastikan folder chatbot kamu persis seperti ini sebelum upload:

```
cacha-chatbot/
├── app.py                        ← aplikasi Streamlit (sudah diubah tema)
├── hybrid_search.py              ← mesin pencari
├── preprocessing.py              ← preprocessing dataset
├── build_tfidf.py                ← build model TF-IDF
├── build_sbert.py                ← build model SBERT
├── requirements.txt              ← dependensi (versi ramping)
├── .gitignore
├── .streamlit/
│   └── config.toml               ← tema warna Cacha
├── data/
│   └── dataset_haid_clean.csv    ← dataset WAJIB ada
└── models/
    ├── sbert_embeddings.npy      ← WAJIB ada
    ├── tfidf_matrix.pkl          ← WAJIB ada
    └── tfidf_vectorizer.pkl      ← WAJIB ada
```

**PENTING:** File di dalam `data/` dan `models/` harus kamu generate
dulu di komputer lokal sebelum di-upload ke GitHub.

---

## Bagian B — Generate Model di Komputer Lokal

Jalankan urutan ini **satu kali** di terminal/cmd:

```bash
# 1. Masuk ke folder chatbot
cd cacha-chatbot

# 2. Install dependensi
pip install -r requirements.txt

# 3. Pastikan dataset_fiqh_haid.csv ada di folder data/
#    lalu jalankan preprocessing
python preprocessing.py

# 4. Build TF-IDF
python build_tfidf.py

# 5. Build SBERT
python build_sbert.py

# 6. Test lokal dulu (opsional)
streamlit run app.py
```

Setelah langkah 5 berhasil, folder `models/` akan berisi:
- `sbert_embeddings.npy`
- `tfidf_matrix.pkl`
- `tfidf_vectorizer.pkl`

---

## Bagian C — Upload ke GitHub

1. Buat akun di https://github.com (kalau belum punya)

2. Buat repository baru:
   - Nama: `cacha-ai` (atau apa saja)
   - Visibility: **Public** (wajib untuk Streamlit Community Cloud gratis)

3. Upload semua file ke repo tersebut.
   Cara termudah lewat browser GitHub:
   - Buka repo → klik **Add file** → **Upload files**
   - Seret semua file + folder sekaligus
   - Klik **Commit changes**

   Atau lewat Git (kalau sudah terinstall):
   ```bash
   git init
   git add .
   git commit -m "initial cacha ai"
   git remote add origin https://github.com/USERNAME/cacha-ai.git
   git push -u origin main
   ```

---

## Bagian D — Deploy di Streamlit Community Cloud (GRATIS)

1. Buka https://streamlit.io/cloud → klik **Sign in with GitHub**

2. Klik **New app** (pojok kanan atas)

3. Isi form:
   - **Repository:** `USERNAME/cacha-ai`
   - **Branch:** `main`
   - **Main file path:** `app.py`

4. Klik **Deploy!**

5. Tunggu 2-5 menit — Streamlit akan install dependensi otomatis.

6. Setelah selesai, kamu akan dapat URL seperti:
   ```
   https://cacha-ai.streamlit.app
   ```
   atau
   ```
   https://USERNAME-cacha-ai-app-XXXXXX.streamlit.app
   ```

---

## Bagian E — Sambungkan ke Web Cacha

Ini bagian terakhir dan paling mudah:

1. Buka file `app.html` di folder `cacha-project/`

2. Cari baris ini (di bagian awal script, sekitar baris 430):
   ```javascript
   const STREAMLIT_URL = '';
   ```

3. Ganti dengan URL Streamlit yang baru kamu dapat:
   ```javascript
   const STREAMLIT_URL = 'https://cacha-ai.streamlit.app';
   ```

4. Simpan `app.html`, refresh browser → buka halaman **Konsultasi AI**
   → chatbot Cacha langsung muncul di dalam aplikasi!

---

## Pertanyaan Umum

**Q: Apakah Streamlit Community Cloud gratis?**
Ya, gratis untuk 1 app publik dengan resource terbatas (RAM 1GB).
Untuk lebih dari 1 app atau resource lebih besar perlu langganan berbayar.

**Q: File model (.npy, .pkl) ukurannya besar, bisa di-upload ke GitHub?**
GitHub batas file 100MB dan total repo 1GB.
- Kalau `sbert_embeddings.npy` < 100MB: langsung upload biasa.
- Kalau > 100MB: pakai **Git LFS** (Large File Storage).
  ```bash
  git lfs install
  git lfs track "*.npy" "*.pkl"
  git add .gitattributes
  git add models/
  git commit -m "add models via LFS"
  ```

**Q: Chatbot muncul tapi tampilannya tidak sesuai tema Cacha?**
Pastikan file `.streamlit/config.toml` ikut ter-upload ke GitHub.
Kalau tidak ada, Streamlit pakai tema default biru.

**Q: Chatbot gagal load di iframe (muncul blank)?**
Beberapa browser memblokir iframe dari domain berbeda.
Solusi: buka URL Streamlit-nya langsung di tab baru dulu,
izinkan cookies/pop-up, baru refresh halaman Cacha.
File `.streamlit/config.toml` sudah mengatur
`enableCORS = false` untuk meminimalkan masalah ini.

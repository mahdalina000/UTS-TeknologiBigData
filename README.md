# 🎓 Smart Campus Attendance Analytics - UTS Teknologi Big Data

**Nama:** Mahdalina  
**NIM:** 230104040127  
**Dosen Pengampu:** Muhayat, M.IT

Project ini dikembangkan untuk memenuhi tugas UTS Mata Kuliah Teknologi Big Data. Sistem ini mensimulasikan monitoring kehadiran mahasiswa di berbagai gedung kampus secara real-time menggunakan PySpark, penyimpanan format Parquet, dan visualisasi dashboard interaktif.

---

## 🛠️ Arsitektur Data Pipeline
1.  **Data Ingestion (PySpark):** Mensimulasikan data tapping kartu mahasiswa secara real-time di 3 lokasi: Fakultas Sains dan Teknologi, Perpustakaan, dan Auditorium.
2.  **Storage (Parquet):** Data hasil agregasi disimpan dalam format Apache Parquet di direktori `/output/` untuk efisiensi penyimpanan dan kecepatan query.
3.  **Machine Learning:** Menggunakan model **Linear Regression** dari Scikit-Learn untuk memprediksi jumlah pengunjung di masa depan berdasarkan jam operasional.
4.  **Dashboard (Streamlit):** Visualisasi data menggunakan Plotly (Area Chart & Gauge Chart) untuk memantau KPI dan status kepadatan gedung.

---

## 📂 Struktur Folder
```text
.
├── dashboard/
│   └── dashboard_230104040127.py  # Script Dashboard & AI
├── scripts/
│   └── main_uts_230104040127.py    # Script Spark Ingestion
├── output/                         # Folder Database Parquet
├── README.md                       # Dokumentasi Project
└── .gitignore                      # Daftar file yang diabaikan Git

🚀 Cara Menjalankan Project
1. Jalankan Ingestion Data (Terminal 1)
Masuk ke folder project dan jalankan script Spark:
python3 scripts/main_uts_230104040127.py

2. Jalankan Dashboard (Terminal 2)
Buka terminal baru, lalu jalankan aplikasi Streamlit:
streamlit run dashboard/dashboard_230104040127.py

🤖 Analisis & Prediksi AI
Sistem ini secara otomatis memberikan analisis status gedung berdasarkan hasil prediksi jam sibuk:
🟢 NORMAL/SEPI: Prediksi < 100 Mahasiswa.
🟡 WASPADA: Prediksi 100 - 250 Mahasiswa.
🔴 PADAT: Prediksi > 250 Mahasiswa.
Berdasarkan tren data, jam sibuk kampus diprediksi terjadi pada rentang waktu 10:00 hingga 14:00.

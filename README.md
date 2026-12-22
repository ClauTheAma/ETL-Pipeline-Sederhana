# ETL Pipeline Sederhana - Data Produk Fashion

Proyek ini adalah pipeline ETL (*Extract, Transform, Load*) sederhana berbasis Python yang mengekstrak data produk fashion dari halaman web (halaman 1–50), membersihkan dan mentransformasi data, lalu memuat hasil bersihnya ke file lokal (`products.csv`) dan Google Sheets.

## Struktur Proyek

```text
submission-pemda/
├── tests/
│   ├── test_extract.py       # Unit test untuk proses ekstraksi
│   ├── test_transform.py     # Unit test untuk proses transformasi
│   └── test_load.py          # Unit test untuk proses load data
├── utils/
│   ├── __init__.py
│   ├── extract.py            # Modul scraping / ekstraksi data
│   ├── transform.py          # Modul pembersihan & transformasi data
│   └── load.py               # Modul penyimpanan ke CSV & Google Sheets
├── .gitignore
├── main.py                   # Entry point utama ETL pipeline
├── products.csv              # Contoh output data bersih (867 baris)
└── requirements.txt          # Daftar dependensi Python
```

## Fitur Utama

* **Extract**: Menarik 1.000 baris data mentah dari halaman 1 hingga 50.
* **Transform**: Membersihkan data duplikat, nilai tidak valid, serta memformat kolom hingga menghasilkan **867 baris data bersih**.
* **Load**:
  * Menyimpan data bersih secara lokal ke `products.csv`.
  * Mengunggah data bersih ke Google Sheets (**Data Produk Fashion**).
* **Testing**: Dilengkapi 6 unit test menggunakan `pytest` untuk memastikan tiap tahap berjalan dengan baik.

## Prasyarat & Instalasi

1. **Clone repository ini**
   ```bash
   git clone [https://github.com/ClauTheAma/ETL-Pipeline-Sederhana.git](https://github.com/ClauTheAma/ETL-Pipeline-Sederhana.git)
   cd ETL-Pipeline-Sederhana
   ```

2. **Buat dan aktifkan virtual environment**
   * **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   * **macOS / Linux:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Install dependensi**
   ```bash
   pip install -r requirements.txt
   ```

## Konfigurasi Google Sheets API

File kredensial API sengaja **tidak** diunggah ke repository ini demi keamanan. Untuk menjalankan fitur unggah ke Google Sheets:

1. Buat **Service Account** di Google Cloud Console dan aktifkan **Google Sheets API** serta **Google Drive API**.
2. Unduh kunci JSON service account, lalu simpan di root folder proyek dengan nama `google-sheets-api.json`.
3. Bagikan akses (*Share* sebagai **Editor**) spreadsheet Google Sheets tujuan ke alamat email service account yang ada di dalam file JSON tersebut.

## Cara Menjalankan

* **Menjalankan ETL Pipeline:**
  ```bash
  python main.py
  ```

* **Menjalankan Unit Tests:**
  ```bash
  python -m pytest -v
  ```

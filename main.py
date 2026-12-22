import os
import pandas as pd
from utils.extract import scrape_page
from utils.transform import transform_data
from utils.load import load_to_csv, load_to_google_sheets

def main():
    print("🎬 Memulai ETL Pipeline Sederhana...")
    
    # 1. EXTRACT
    raw_data = []
    print("🌐 Mengekstrak data dari halaman 1 sampai 50...")
    for page in range(1, 51):
        page_data = scrape_page(page)
        raw_data.extend(page_data)
    print(f"📥 Total data mentah berhasil ditarik: {len(raw_data)} baris.")
    
    # 2. TRANSFORM
    print("⚡ Memulai proses transformasi dan pembersihan data...")
    df_clean = transform_data(raw_data)
    print(f"✨ Total data bersih setelah ditransformasi: {len(df_clean)} baris.")
    
    # 3. LOAD
    csv_filename = 'products.csv' 
    print(f"💾 Menyimpan berkas lokal ke '{csv_filename}'...")
    load_to_csv(df_clean, csv_filename)
    
    print("☁️ Mengunggah data bersih ke Google Sheets...")
    json_keyfile = 'google-sheets-api.json'
    spreadsheet_name = 'Data Produk Fashion'
    
    if os.path.exists(csv_filename):
        df_to_upload = pd.read_csv(csv_filename)
        load_to_google_sheets(df_to_upload, json_keyfile, spreadsheet_name)
    else:
        print(f"❌ Gagal mengunggah! Berkas '{csv_filename}' tidak ditemukan.")

    print("🏁 ETL Pipeline Selesai Sempurna!")

if __name__ == "__main__":
    main()
import pandas as pd
import numpy as np

def transform_data(raw_data):
    if not raw_data:
        return pd.DataFrame()
        
    df = pd.DataFrame(raw_data)
    
    # 1. TAHAP TRANSFORMASI
    df['name'] = df['name'].astype(str).str.strip()
    df['gender'] = df['gender'].astype(str).str.replace('Gender:', '', case=False).str.strip()
    df['size'] = df['size'].astype(str).str.replace('Size:', '', case=False).str.strip()
    
    df['colors'] = df['colors'].astype(str).str.extract(r'(\d+)')[0]
    df['colors'] = pd.to_numeric(df['colors'], errors='coerce').fillna(1).astype(int)
    
    df['price'] = df['price'].astype(str).str.replace('$', '', regex=False).str.replace(',', '', regex=False).str.strip()
    df['price'] = pd.to_numeric(df['price'], errors='coerce') * 16000.0
    
    df['rating'] = df['rating'].astype(str).str.extract(r'([\d.]+)')[0]
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')
    
    # Ditambahkan 'N/A', 'n/a', dan 'NA' untuk menangkap data hantu yang bikin miss 1 baris
    df = df.replace(['nan', 'None', '', 'Unknown', 'Unknown Product', 'N/A', 'n/a', 'NA'], np.nan)
    
    # 2. TAHAP PEMBERSIHAN (CLEANSING)
    # Kolom 'name' dimasukkan ke subset dropna agar data tanpa nama ikut terbuang
    df = df.dropna(subset=['name', 'price', 'rating'])
    df = df.drop_duplicates(subset=['name'], keep='first')
    
    return df
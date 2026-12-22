import pandas as pd
import gspread
import os
import json

def load_to_csv(df, filename='products.csv'):
    try:
        os.makedirs(os.path.dirname(filename) or '.', exist_ok=True)
        df.to_csv(filename, index=False)
        print(f"✅ Data saved to '{filename}' successfully!")
    except Exception as e: 
        print(f"❌ Failed to load to CSV: {e}")

def load_to_google_sheets(df, json_keyfile, spreadsheet_name):
    try:
        if not os.path.exists(json_keyfile):
            print(f"❌ File '{json_keyfile}' tidak ditemukan!")
            return

        with open(json_keyfile, 'r') as f: 
            creds_dict = json.load(f)
        
        client = gspread.service_account_from_dict(creds_dict)
        sheet = client.open(spreadsheet_name).get_worksheet(0)
        sheet.clear()
        
        df_filled = df.fillna("")
        data_to_upload = [df_filled.columns.values.tolist()] + df_filled.values.tolist()
        sheet.update(values=data_to_upload, range_name="A1")
        print(f"✅ Data successfully uploaded to Google Sheets '{spreadsheet_name}'!")
        
    except Exception as e: 
        print(f"❌ Failed to load to Google Sheets: {e}")
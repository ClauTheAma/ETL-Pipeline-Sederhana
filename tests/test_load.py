import sys
import os
# Inject path agar mengenali folder utils di luar folder tests
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
import pandas as pd
from utils.load import load_to_csv, load_to_google_sheets

class TestLoad(unittest.TestCase):
    def setUp(self):
        self.test_df = pd.DataFrame([{'name': 'Kaos', 'price': 50000.0, 'rating': 4.8}])
        # Menulis CSV testing di dalam folder tests agar tidak mengotori root folder utama
        self.test_filename = 'tests/test_products_output.csv'

    def test_load_to_csv_success(self):
        """Uji fungsionalitas ekspor ke flat file .csv"""
        load_to_csv(self.test_df, self.test_filename)
        self.assertTrue(os.path.exists(self.test_filename))
        df_check = pd.read_csv(self.test_filename)
        self.assertEqual(df_check.iloc[0]['name'], 'Kaos')

    def test_load_to_google_sheets_invalid_key_handling(self):
        """Uji error handling jika file service account json gadungan"""
        try:
            load_to_google_sheets(self.test_df, 'file_fiktif_tidak_ada.json', 'Data Produk Fashion')
            executed_without_crash = True
        except Exception:
            executed_without_crash = False
        self.assertTrue(executed_without_crash)

    def tearDown(self):
        # Hapus berkas CSV sampah setelah test kelar
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)

if __name__ == '__main__':
    unittest.main()
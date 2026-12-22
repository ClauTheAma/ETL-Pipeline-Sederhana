import sys
import os
# Inject path agar mengenali folder utils di luar folder tests
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
import pandas as pd
from utils.transform import transform_data

class TestTransform(unittest.TestCase):
    def setUp(self):
        # 4 Mock data tiruan yang dirancang khusus untuk menguji logika pembersihan data kotor
        self.mock_raw_data = [
            {
                'name': ' Kemeja Flanel ', 
                'price': '$10.00', 
                'rating': '4.5 / 5', 
                'colors': '3 Colors', 
                'size': 'Size: M', 
                'gender': 'Gender: Men'
            },
            {
                'name': 'Kemeja Flanel ', # DUPLIKAT NAMA (Harus dibuang oleh drop_duplicates)
                'price': '$10.00', 
                'rating': '4.5', 
                'colors': '1 Color', 
                'size': 'Size: M', 
                'gender': 'Gender: Men'
            },
            {
                'name': 'Unknown Product', 
                'price': 'Unknown',     # PRICE INVALID (Memicu dropna pada subset price)
                'rating': '4.0', 
                'colors': '2 Colors', 
                'size': 'Size: L', 
                'gender': 'Gender: Unisex'
            },
            {
                'name': 'Kaos Polos', 
                'price': '$12.00', 
                'rating': 'Unknown',     # RATING INVALID (Memicu dropna pada subset rating)
                'colors': '1 Color', 
                'size': 'Size: S', 
                'gender': 'Gender: Women'
            }
        ]

    def test_transform_cleansing_logic(self):
        """Uji apakah duplikat, invalid data, kurs, dan string stripping bekerja"""
        df_result = transform_data(self.mock_raw_data)
        
        # Sekarang dari 4 data di atas, dipastikan hanya 1 data ('Kemeja Flanel') yang lolos bersih!
        self.assertEqual(len(df_result), 1) 
        
        row = df_result.iloc[0]
        self.assertEqual(row['price'], 160000.0) # Kurs $10 -> Rp160.000
        self.assertEqual(row['size'], 'M')       # "Size: M" -> "M"
        self.assertEqual(row['gender'], 'Men')   # "Gender: Men" -> "Men"
        self.assertEqual(row['colors'], 3)       # "3 Colors" -> 3
        self.assertEqual(row['name'], 'Kemeja Flanel')

    def test_transform_empty_input(self):
        """Uji jika input data mentah kosong"""
        df_empty = transform_data([])
        self.assertTrue(df_empty.empty)

if __name__ == '__main__':
    unittest.main()
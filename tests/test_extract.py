import sys
import os
# Inject path agar mengenali folder utils di luar folder tests
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
from utils.extract import scrape_page

class TestExtract(unittest.TestCase):
    def test_scrape_page_structure(self):
        """Uji kelayakan struktur scrape halaman pertama"""
        data = scrape_page(1)
        self.assertIsInstance(data, list)
        if len(data) > 0:
            first_product = data[0]
            self.assertIsInstance(first_product, dict)
            self.assertIn('name', first_product)
            self.assertIn('price', first_product)
            self.assertIn('rating', first_product)

    def test_scrape_invalid_page_handling(self):
        """Uji ketahanan handling jika input halaman salah"""
        data = scrape_page("invalid_page_number")
        self.assertEqual(data, [])

if __name__ == '__main__':
    unittest.main()
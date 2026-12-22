import requests
from bs4 import BeautifulSoup

def scrape_page(page_number):
    url = f"https://fashion-studio.dicoding.dev/page{page_number}"
    if page_number == 1:
        url = "https://fashion-studio.dicoding.dev/"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        page_products = []
        cards = soup.find_all('div', class_='collection-card')

        for card in cards:
            details = card.find_all('p', style=lambda x: x and 'font-size: 14px' in x)
            price_tag = card.find('span', class_='price') or card.find('p', class_='price')

            product = {
                'name': card.find('h3', class_='product-title').get_text(strip=True) if card.find('h3', class_='product-title') else "Unknown",
                'price': price_tag.get_text(strip=True) if price_tag else "N/A",
                'rating': details[0].get_text(strip=True) if len(details) > 0 else "N/A",
                'colors': details[1].get_text(strip=True) if len(details) > 1 else "N/A",
                'size': details[2].get_text(strip=True) if len(details) > 2 else "N/A",
                'gender': details[3].get_text(strip=True) if len(details) > 3 else "N/A"
            }
            page_products.append(product)
        return page_products
    except Exception as e:
        print(f"❌ Error scraping page {page_number}: {e}")
        return []
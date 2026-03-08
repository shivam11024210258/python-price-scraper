import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import time
import random
from datetime import datetime

class PriceMonitor:
    def __init__(self):
        self.session = requests.Session()
        self.products = []
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)',
        ]

    def get_headers(self):
        return {
            'User-Agent': random.choice(self.user_agents),
        }

    def scrape_products(self, url, source_name):

        print("Scraping:", url)

        response = self.session.get(url, headers=self.get_headers())

        soup = BeautifulSoup(response.text, 'html.parser')

        product_cards = soup.find_all("div")

        for card in product_cards:

            name = card.get_text(strip=True)

            if name:
                self.products.append({
                    "source": source_name,
                    "name": name,
                    "scraped_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                })

    def save_to_csv(self):

        df = pd.DataFrame(self.products)

        df.to_csv("price_data.csv", index=False)

        print("Saved to CSV")

if __name__ == "__main__":

    monitor = PriceMonitor()

    monitor.scrape_products(
        "https://books.toscrape.com/",
        "Example Store"
    )

    monitor.save_to_csv()
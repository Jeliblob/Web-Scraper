import requests
from bs4 import BeautifulSoup
from database import *
import time

def scrape(url):
    response = requests.get(url)
    response.encoding = "utf-8"
    bs = BeautifulSoup(response.text, "html.parser")

    for item in bs.select("article.product_pod"):
        name = item.select_one("h3 a")["title"]
        price = float(item.select_one(".price_color").text.strip().replace("£", ""))
        save_product(name, price, url)



if __name__ == "__main__":
    if __name__ == "__main__":
        create_table()
        num = int(input("How many pages do you want to scrape?: "))
        for i in range(1, num+1):
            url = f"https://books.toscrape.com/catalogue/page-{i}.html"
            print(f"Scraping page {i}...")
            scrape(url)
            time.sleep(0.0001)


import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "https://quotes.toscrape.com/page/{}/"
START_PAGE = 1
END_PAGE = 5          # ubah sesuai kebutuhan
OUTPUT_FILE = "quotes_pagination.xlsx"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

quotes_data = []

for page in range(START_PAGE, END_PAGE + 1):
    print(f"Scraping page {page}...")

    url = BASE_URL.format(page)
    response = requests.get(url, headers=HEADERS)

    if response.status_code != 200:
        print(f"Page {page} gagal diakses, skip.")
        continue

    soup = BeautifulSoup(response.text, "html.parser")
    quotes = soup.find_all("div", class_="quote")

    if not quotes:
        print(f"Tidak ada data di page {page}, stop.")
        break

    for quote in quotes:
        text_tag = quote.find("span", class_="text")
        author_tag = quote.find("small", class_="author")
        tags_tag = quote.find_all("a", class_="tag")

        text = text_tag.text.strip() if text_tag else "N/A"
        author = author_tag.text.strip() if author_tag else "N/A"
        tags = ", ".join([tag.text for tag in tags_tag])

        quotes_data.append({
            "Quote": text,
            "Author": author,
            "Tags": tags,
            "Page": page
        })

df = pd.DataFrame(quotes_data)
df.to_excel(OUTPUT_FILE, index=False)

print(f"\nSelesai. Data disimpan ke '{OUTPUT_FILE}'")

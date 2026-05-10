import json
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup

URL = "https://www.shl.com/solutions/products/product-catalog/"

def scrape_shl_catalog():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    print("Opening SHL catalog...")
    driver.get(URL)

    time.sleep(8)

    html = driver.page_source
    driver.quit()

    soup = BeautifulSoup(html, "html.parser")

    assessments = []
    seen_urls = set()

    links = soup.find_all("a", href=True)

    for link in links:
        href = link["href"]
        name = link.get_text(strip=True)

        if "/products/" in href and name:
            if not href.startswith("http"):
                href = "https://www.shl.com" + href

            if href not in seen_urls:
                seen_urls.add(href)

                assessments.append({
                    "name": name,
                    "url": href,
                    "test_type": "Unknown"
                })

    with open("data/shl_data.json", "w", encoding="utf-8") as f:
        json.dump(assessments, f, indent=4)

    print(f"Saved {len(assessments)} assessments successfully!")

if __name__ == "__main__":
    scrape_shl_catalog()
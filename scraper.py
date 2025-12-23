# scraper.py
import re
import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-IN,en;q=0.9",
}

def fetch_page(url: str) -> str:
    res = requests.get(url, headers=HEADERS, timeout=20)
    res.raise_for_status()
    return res.text


def parse_flipkart_product(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")

    # ---------- PRODUCT NAME ----------
    title = "Unknown product"

    # New Flipkart layout (your HTML)
    title_tag = soup.select_one("h1.CEn5rD span.LMizgS")
    if title_tag:
        title = title_tag.get_text(strip=True)

    # Fallback (older layout)
    if title == "Unknown product":
        fallback = soup.select_one("h1 span")
        if fallback:
            title = fallback.get_text(strip=True)

    # ---------- PRICE ----------
    price = None
    price_tag = soup.find("div", class_="hZ3P6w bnqy13")
    if price_tag:
        m = re.search(r"[\d,]+", price_tag.get_text())
        if m:
            price = int(m.group(0).replace(",", ""))

    # ---------- AVAILABILITY ----------
    available = False
    page_text = soup.get_text(" ", strip=True)

    # In stock indicators
    if re.search(r"Secure delivery by|Delivery by", page_text, re.I):
        available = True

    # Out of stock indicators (override)
    if re.search(r"Sold Out|Currently unavailable|Out of stock", page_text, re.I):
        available = False

    return {
        "title": title,
        "price": price,
        "available": available
    }

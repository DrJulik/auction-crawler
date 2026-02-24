# crawler/parser.py

from typing import List

from bs4 import BeautifulSoup
from urllib.parse import urljoin

from .config import BASE_URL


def parse_listings(html: str) -> List[dict]:
    """
    Parse auction listing page HTML and return a list of items.

    Each item:
    {
        "title": str,
        "url": str
    }
    """
    soup = BeautifulSoup(html, "html.parser")
    listings: List[dict] = []

    # Adjust selector if site structure changes
    for anchor in soup.select("a.listing-tile-title-link"):
        title = anchor.get_text(strip=True)
        href = anchor.get("href")

        if not title or not href:
            continue

        full_url = urljoin(BASE_URL, href)

        listings.append({
            "title": title,
            "url": full_url,
        })

    return listings
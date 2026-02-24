# crawler/main.py

import argparse
from typing import Optional
from urllib.parse import urlencode

from .config import BASE_URL, PER_PAGE
from .fetcher import fetch, FetchError
from .parser import parse_listings
from .database import get_connection, init_db, save_matches


def build_url(
    *,
    auction: str,
    page: int,
    category: Optional[int],
) -> str:
    """
    Build auction URL with proper query params.
    """
    path = f"{BASE_URL}/auctions/{auction}"

    params = {
        "per_page": PER_PAGE,
        "page": page,
    }

    if category is not None:
        params["category"] = category

    return f"{path}?{urlencode(params)}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Auction search crawler")

    parser.add_argument("search_term", help="Search term (substring match)")

    parser.add_argument(
        "--auction",
        default="all",
        help="Auction id (numeric) or 'all' (default)",
    )

    parser.add_argument(
        "--category",
        type=int,
        default=None,
        help="Category id (1-21)",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_args()

    search_term = args.search_term.lower()
    auction = args.auction
    category = args.category

    conn = get_connection()
    try:
        init_db(conn)

        page = 1

        while True:
            url = build_url(
                auction=auction,
                page=page,
                category=category,
            )

            print(f"[Page {page}] Crawling: {url}")

            try:
                html = fetch(url)
            except FetchError as e:
                print(f"Error fetching page: {e}")
                break

            listings = parse_listings(html)

            if not listings:
                print("No more listings found. Stopping.")
                break

            matched = [
                item for item in listings
                if search_term in item["title"].lower()
            ]

            inserted = save_matches(
                conn,
                matched,
                search_term=search_term,
                category=category,
                auction=str(auction),
            )

            print(
                f"Found {len(listings)} listings | "
                f"{len(matched)} matched | "
                f"{inserted} new saved"
            )

            # Last page: fewer listings than requested
            if len(listings) < PER_PAGE:
                print("Last page reached. Stopping.")
                break

            page += 1

            # Safety stop (prevents infinite crawl if site changes)
            if page > 50:
                print("Safety stop reached (50 pages).")
                break
    finally:
        conn.close()


if __name__ == "__main__":
    main()
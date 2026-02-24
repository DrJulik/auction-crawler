# crawler/fetcher.py

import random
import time
import requests
from .config import REQUEST_TIMEOUT

DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}


class FetchError(Exception):
    pass


def fetch(url: str, *, min_delay: float = 1.0, max_delay: float = 5.0) -> str:
    """
    Fetch a single URL with polite random delay.
    Raises FetchError on non-200 responses.
    """

    # Polite human-like pause
    time.sleep(random.uniform(min_delay, max_delay))

    try:
        response = requests.get(
            url,
            headers=DEFAULT_HEADERS,
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        return response.text

    except requests.RequestException as exc:
        raise FetchError(f"Failed to fetch {url}: {exc}") from exc
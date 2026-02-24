"""Crawler configuration."""

import os
from pathlib import Path

# Load from .env if present (e.g. via python-dotenv)
_env_path = Path(__file__).resolve().parent.parent / ".env"
if _env_path.exists():
    try:
        from dotenv import load_dotenv
        load_dotenv(_env_path)
    except ImportError:
        pass

# Example settings – adjust as needed
BASE_URL = os.getenv("BASE_URL", "")
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "30"))
DB_PATH = os.getenv("DB_PATH", "data/crawler.db")
PER_PAGE = 100
MAX_PAGES = 10
# Auction Crawler

Crawler for auction listings: fetch pages, parse content, and store in a local database.

## Structure

```
├── crawler/
│   ├── __init__.py
│   ├── config.py      # Settings (env, URLs, timeouts)
│   ├── fetcher.py     # HTTP fetching
│   ├── parser.py      # HTML parsing
│   ├── database.py    # SQLite storage
│   └── main.py        # Entry point
├── .env
├── requirements.txt
└── README.md
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

Copy `.env` and set `BASE_URL` (and any other variables) as needed.

## Run

```bash
python -m crawler.main
```

## Extending

- **config.py**: Add env vars and defaults.
- **fetcher.py**: Add retries, headers, or async if needed.
- **parser.py**: Implement `parse_listing` / `parse_detail` for your target site.
- **database.py**: Extend `init_schema` and add insert/query helpers.
- **main.py**: Wire URLs → fetch → parse → store in a loop or scheduler.

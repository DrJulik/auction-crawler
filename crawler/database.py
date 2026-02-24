# crawler/database.py

import sqlite3
from typing import Any, Dict, Iterable, Optional

from .config import DB_PATH


def get_connection() -> sqlite3.Connection:
    """
    Create and return a SQLite connection.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(conn: sqlite3.Connection) -> None:
    """
    Create tables if they do not exist.
    """
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS matches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            url TEXT NOT NULL UNIQUE,
            search_term TEXT NOT NULL,
            category INTEGER,
            auction TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.commit()


def save_matches(
    conn: sqlite3.Connection,
    items: Iterable[Dict[str, Any]],
    *,
    search_term: str,
    category: Optional[int],
    auction: str,
) -> int:
    """
    Save matched items.
    Returns number of newly inserted rows.
    """
    inserted = 0

    for item in items:
        try:
            conn.execute(
                """
                INSERT INTO matches (title, url, search_term, category, auction)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    item["title"],
                    item["url"],
                    search_term,
                    category,
                    auction,
                ),
            )
            inserted += 1
        except sqlite3.IntegrityError:
            # URL already exists (UNIQUE constraint)
            pass

    conn.commit()
    return inserted
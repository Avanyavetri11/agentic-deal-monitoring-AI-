# storage.py
import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE_DIR, "watchdog.db")

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS state (
            url TEXT PRIMARY KEY,
            title TEXT,
            price INTEGER,
            available INTEGER,
            updated_at TEXT
        )
    """)
    conn.commit()
    conn.close()


def get_state(url):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT title, price, available FROM state WHERE url=?", (url,))
    row = c.fetchone()
    conn.close()

    if not row:
        return None

    return {
        "title": row[0],
        "price": row[1],
        "available": bool(row[2])
    }


def save_state(url, title, price, available):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""
        INSERT OR REPLACE INTO state (url, title, price, available, updated_at)
        VALUES (?, ?, ?, ?, ?)
    """, (
        url,
        title,
        price,
        1 if available else 0,
        datetime.utcnow().isoformat()
    ))
    conn.commit()
    conn.close()

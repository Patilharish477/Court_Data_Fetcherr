import sqlite3
from datetime import datetime

DB_PATH = "database.db"


def log_query(case_type, case_number, filing_year, raw_html):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS queries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_type TEXT NOT NULL,
            case_number TEXT NOT NULL,
            filing_year TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            raw_html TEXT
        )
    """)

    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    cursor.execute("""
        INSERT INTO queries (case_type, case_number, filing_year, timestamp, raw_html)
        VALUES (?, ?, ?, ?, ?)
    """, (case_type, case_number, filing_year, timestamp, raw_html))

    conn.commit()
    conn.close()

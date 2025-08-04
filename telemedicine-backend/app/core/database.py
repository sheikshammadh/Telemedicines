import sqlite3
from typing import Generator

def get_db() -> Generator[sqlite3.Connection, None, None]:
    conn = sqlite3.connect("test.db")
    conn.row_factory = sqlite3.Row  # So rows behave like dictionaries
    try:
        yield conn
    finally:
        conn.close()

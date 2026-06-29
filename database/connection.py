import sqlite3
from contextlib import contextmanager
import os

# DB path relative to the project root
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reviews.db")

@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

def create_tables():
    with get_connection() as conn:
        cursor = conn.cursor()
        
        # reviews table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                review_text TEXT NOT NULL,
                source TEXT DEFAULT 'manual',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # analysis_results table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analysis_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                review_id INTEGER NOT NULL,
                sentiment TEXT NOT NULL,
                confidence REAL DEFAULT 0.0,
                keywords TEXT,
                summary TEXT,
                FOREIGN KEY (review_id) REFERENCES reviews (id)
            )
        """)

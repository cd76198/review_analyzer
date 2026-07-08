import psycopg2
from psycopg2.extras import DictCursor
from contextlib import contextmanager
import os

from dotenv import load_dotenv
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

@contextmanager
def get_connection():
    if not DATABASE_URL:
        raise ValueError("DATABASE_URL 환경변수가 설정되지 않았습니다.")
        
    conn = psycopg2.connect(DATABASE_URL, cursor_factory=DictCursor)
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
        with conn.cursor() as cursor:
            # reviews table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS reviews (
                    id SERIAL PRIMARY KEY,
                    review_text TEXT NOT NULL,
                    source TEXT DEFAULT 'manual',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # analysis_results table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS analysis_results (
                    id SERIAL PRIMARY KEY,
                    review_id INTEGER NOT NULL,
                    sentiment TEXT NOT NULL,
                    confidence REAL DEFAULT 0.0,
                    keywords TEXT,
                    summary TEXT,
                    FOREIGN KEY (review_id) REFERENCES reviews (id)
                )
            """)

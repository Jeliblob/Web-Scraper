import sqlite3
from datetime import datetime

def create_table():
    connection = sqlite3.connect("data.db")
    cursor = connection.cursor()
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL,
                url TEXT,
                scraped_at TEXT NOT NULL
            )
        """)
    connection.commit()
    connection.close()

def save_product(n, p, url):
    connection = sqlite3.connect("data.db")
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO products (name, price, url, scraped_at) VALUES (?, ?, ?, ?)",
        (n, p, url, datetime.now().isoformat())
    )
    connection.commit()
    connection.close()

def get_connection():
    return sqlite3.connect("data.db")
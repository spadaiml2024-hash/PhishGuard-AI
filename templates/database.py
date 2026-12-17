
import sqlite3

def create_table():
    conn = sqlite3.connect("phishguard.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            prediction TEXT NOT NULL,
            confidence REAL NOT NULL,
            scan_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

def save_scan(url, prediction, confidence):
    conn = sqlite3.connect("phishguard.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO scan_history (url, prediction, confidence) VALUES (?, ?, ?)",
        (url, prediction, confidence)
    )

    conn.commit()
    conn.close()

def get_history():
    conn = sqlite3.connect("phishguard.db")
    cursor = conn.cursor()

    cursor.execute("SELECT url, prediction, confidence, scan_time FROM scan_history ORDER BY id DESC")
    records = cursor.fetchall()

    conn.close()
    return records

def clear_history():
    conn = sqlite3.connect("phishguard.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM scan_history")
    conn.commit()
    conn.close()

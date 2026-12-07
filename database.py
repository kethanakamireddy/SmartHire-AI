
import sqlite3

DB_NAME = "smarthire.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():

    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            filename TEXT,

            score REAL,

            matched_skills TEXT,

            missing_skills TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_analysis(filename, score, matched, missing):

    conn = get_connection()

    conn.execute("""
        INSERT INTO history
        (filename, score, matched_skills, missing_skills)
        VALUES (?, ?, ?, ?)
    """, (
        filename,
        score,
        ", ".join(matched),
        ", ".join(missing)
    ))

    conn.commit()
    conn.close()


def get_history():

    conn = get_connection()

    cursor = conn.execute("""
        SELECT * FROM history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return records

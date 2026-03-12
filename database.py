import sqlite3

def create_db():

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        roll TEXT UNIQUE,
        math INTEGER,
        science INTEGER,
        english INTEGER,
        computer INTEGER,
        social INTEGER,
        total INTEGER,
        average REAL,
        grade TEXT,
        result TEXT
    )
    """)

    conn.commit()
    conn.close()
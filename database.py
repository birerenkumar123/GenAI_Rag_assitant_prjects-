import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("rag_history.db")

def init_db():
    with sqlite3.connect(DB_PATH) as con:
        con.execute('''CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )''')

def save_chat(question, answer):
    with sqlite3.connect(DB_PATH) as con:
        con.execute("INSERT INTO chat_history(question, answer) VALUES (?, ?)", (question, answer))

def get_history(limit=50):
    with sqlite3.connect(DB_PATH) as con:
        return con.execute(
            "SELECT question, answer, created_at FROM chat_history ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()

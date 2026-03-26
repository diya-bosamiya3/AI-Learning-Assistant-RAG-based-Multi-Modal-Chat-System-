import sqlite3

conn = sqlite3.connect("chat.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS chats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT,
    message TEXT
)
""")

conn.commit()


def save_message(role, message):
    cursor.execute(
        "INSERT INTO chats (role, message) VALUES (?, ?)",
        (role, message)
    )
    conn.commit()


def get_messages():
    cursor.execute("SELECT role, message FROM chats")
    return cursor.fetchall()


def clear_chat():
    cursor.execute("DELETE FROM chats")
    conn.commit()
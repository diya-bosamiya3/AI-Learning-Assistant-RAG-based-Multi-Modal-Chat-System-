import sqlite3

conn = sqlite3.connect("chat.db", check_same_thread=False)
cursor = conn.cursor()

# Chats table (stores chat sessions)
cursor.execute("""
CREATE TABLE IF NOT EXISTS chat_sessions (
    chat_id TEXT PRIMARY KEY,
    title TEXT
)
""")

# Messages table
cursor.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    chat_id TEXT,
    role TEXT,
    message TEXT
)
""")

conn.commit()


# ✅ Create new chat
def create_chat(chat_id, title="New Chat"):
    cursor.execute(
        "INSERT INTO chat_sessions (chat_id, title) VALUES (?, ?)",
        (chat_id, title)
    )
    conn.commit()


# ✅ Save message
def save_message(chat_id, role, message):
    cursor.execute(
        "INSERT INTO messages (chat_id, role, message) VALUES (?, ?, ?)",
        (chat_id, role, message)
    )
    conn.commit()


# ✅ Get messages of one chat
def get_messages(chat_id):
    cursor.execute(
        "SELECT role, message FROM messages WHERE chat_id=?",
        (chat_id,)
    )
    return cursor.fetchall()


# ✅ Get all chats
def get_all_chats():
    cursor.execute("SELECT chat_id, title FROM chat_sessions")
    return cursor.fetchall()


# ✅ Delete chat
def delete_chat(chat_id):
    cursor.execute("DELETE FROM messages WHERE chat_id=?", (chat_id,))
    cursor.execute("DELETE FROM chat_sessions WHERE chat_id=?", (chat_id,))
    conn.commit()

def update_chat_title(chat_id, title):
    cursor.execute(
        "UPDATE chat_sessions SET title=? WHERE chat_id=?",
        (title, chat_id)
    )
    conn.commit()
import sqlite3

# Connect to the database (creates it if it doesn't exist)
conn = sqlite3.connect("chatbot.db", check_same_thread=False)
cursor = conn.cursor()

# Create messages table
cursor.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    role TEXT,
    message TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

# Create memories table
cursor.execute("""
CREATE TABLE IF NOT EXISTS memories(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    memory_key TEXT,
    memory_value TEXT,
    UNIQUE(user_id, memory_key)
)
""")

conn.commit()


def save_message(user_id, role, message):
    cursor.execute(
        "INSERT INTO messages (user_id, role, message) VALUES (?, ?, ?)",
        (user_id, role, message)
    )
    conn.commit()


def load_history(user_id):
    cursor.execute(
        "SELECT role, message FROM messages WHERE user_id=? ORDER BY id",
        (user_id,)
    )

    rows = cursor.fetchall()

    history = [{
        "role": "system",
        "content": "You are Navee, a friendly AI assistant."
    }]

    for role, message in rows:
        history.append({
            "role": role,
            "content": message
        })

    return history

def clear_history(user_id):
    cursor.execute(
        "DELETE FROM messages WHERE user_id=?",
        (user_id,)
    )
    conn.commit()


def get_recent_messages(user_id, limit=10):

    cursor.execute(
        """
        SELECT role, message
        FROM messages
        WHERE user_id=?
        ORDER BY id DESC
        LIMIT ?
        """,
        (user_id, limit)
    )

    rows = cursor.fetchall()

    return rows[::-1]


def save_memory(user_id, key, value):

    cursor.execute(
        """
        INSERT INTO memories(user_id, memory_key, memory_value)
        VALUES (?, ?, ?)
        ON CONFLICT(user_id, memory_key)
        DO UPDATE SET memory_value=excluded.memory_value
        """,
        (user_id, key, value)
    )

    conn.commit()


def load_memories(user_id):

    cursor.execute(
        """
        SELECT memory_key, memory_value
        FROM memories
        WHERE user_id=?
        """,
        (user_id,)
    )

    rows = cursor.fetchall()

    return rows
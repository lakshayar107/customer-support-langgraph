import sqlite3

# Create/Open database
conn = sqlite3.connect("memory.db")

cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customer_memory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    issue TEXT
)
""")

conn.commit()


# -----------------------------
# Store customer conversation
# -----------------------------
def store_memory(name, issue):
    cursor.execute(
        "INSERT INTO customer_memory (customer_name, issue) VALUES (?, ?)",
        (name, issue)
    )
    conn.commit()


# -----------------------------
# Recall previous issue
# -----------------------------
def recall_memory(name):
    cursor.execute(
        "SELECT issue FROM customer_memory WHERE customer_name=? ORDER BY id DESC LIMIT 1",
        (name,)
    )

    row = cursor.fetchone()

    if row:
        return row[0]

    return "No previous issue found."


# -----------------------------
# Demo
# -----------------------------

store_memory("David", "Billing issue")

print("Customer: My name is David. I have a billing issue.\n")

print("Customer: What was my previous support issue?\n")

print("Assistant:")

print(recall_memory("David"))

conn.close()
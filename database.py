import sqlite3

conn = sqlite3.connect("agriculture.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    module TEXT,
    result TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully")
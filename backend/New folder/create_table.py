import sqlite3

# create/connect database
conn = sqlite3.connect("database.db")

cursor = conn.cursor()

# create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    email TEXT,
    password TEXT,
    verified INTEGER DEFAULT 0
)
""")

conn.commit()
conn.close()

print("Users table created successfully!")
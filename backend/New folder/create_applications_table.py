import sqlite3

conn = sqlite3.connect("database.db")

conn.execute("""
CREATE TABLE applications(
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT,
job_title TEXT
)
""")

conn.commit()
conn.close()

print("Applications table created!")
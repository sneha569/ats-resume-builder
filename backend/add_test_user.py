import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

# Insert a test user
try:
    c.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("testuser", "testpass"))
    conn.commit()
    print("Test user added successfully.")
except sqlite3.IntegrityError:
    print("Username already exists.")

# Fetch data to confirm
c.execute("SELECT * FROM users;")
rows = c.fetchall()
print("\nData in 'users' table:")
for row in rows:
    print(row)

conn.close()

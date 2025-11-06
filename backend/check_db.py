import sqlite3
import os

# Path to your database
DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

# Connect to the database
conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

# List all tables
c.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = c.fetchall()
print("Tables in database:", tables)

# Check columns and data for 'users' table
c.execute("PRAGMA table_info(users);")
columns = c.fetchall()
print("\nColumns in 'users' table:")
for col in columns:
    print(col)

c.execute("SELECT * FROM users;")
rows = c.fetchall()
print("\nData in 'users' table:")
for row in rows:
    print(row)

conn.close()

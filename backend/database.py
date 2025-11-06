# database.py
import sqlite3

# Create database file
conn = sqlite3.connect('users.db')
c = conn.cursor()

# Create table for users
c.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
''')

conn.commit()
conn.close()

print("Database and table created successfully!")

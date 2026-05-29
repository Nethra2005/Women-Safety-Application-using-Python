import sqlite3

conn = sqlite3.connect('women_safety.db')

cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS alerts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    location TEXT
)
''')

conn.commit()
conn.close()

print("Database Created Successfully")
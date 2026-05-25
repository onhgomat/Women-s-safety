import sqlite3

conn = sqlite3.connect("women_safety.db")

cursor = conn.cursor()

print("\n--- TABLES ---")

cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table';"
)

tables = cursor.fetchall()

print(tables)

print("\n--- THREATS DATA ---")

cursor.execute("SELECT * FROM threats")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()
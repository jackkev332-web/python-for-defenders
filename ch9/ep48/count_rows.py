"""How many incidents does each database file hold?"""
import sqlite3
import sys

print("what each file holds:")
for name in sys.argv[1:]:
    db = sqlite3.connect(name)
    query = "SELECT COUNT(*), MAX(day) FROM attempts"
    total, newest = db.execute(query).fetchone()
    db.close()
    print(f"{name:13}{total:>5}  newest: {newest}")

"""Episode 48's challenge: which copies should stay?"""
import sqlite3
from pathlib import Path


def count(path):
    db = sqlite3.connect(path)
    found = db.execute("SELECT count(*) FROM attempts")
    total = found.fetchone()[0]
    db.close()
    return total


copies = sorted(Path("copies").glob("incidents-*.db"))
newest = count(copies[-1])
print("which copies stay?")
for path in copies:
    rows = count(path)
    if path == copies[-1]:
        why = "keep: newest"
    elif rows > newest:
        why = "keep: more rows"
    else:
        why = "delete"
    print(path.stem[-10:], f"{rows} rows ", why)

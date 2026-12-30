"""Three dated practice copies of the database."""
import sqlite3
from pathlib import Path

COPIES = {"2027-03-20": 1500, "2027-03-21": 1000,
          "2027-03-22": 1100}

Path("copies").mkdir(exist_ok=True)
for day, rows in COPIES.items():
    path = Path("copies") / f"incidents-{day}.db"
    path.unlink(missing_ok=True)
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE attempts (n INTEGER)")
    db.executemany("INSERT INTO attempts VALUES (?)",
                   [(n,) for n in range(rows)])
    db.commit()
    db.close()
print("made three dated practice copies")

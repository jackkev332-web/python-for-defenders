"""Make the practice database: older incidents."""
import sqlite3
from pathlib import Path

DB = "incidents.db"
TABLE = """
CREATE TABLE attempts (
    day TEXT, server TEXT, ip TEXT,
    user TEXT, fails INTEGER,
    PRIMARY KEY (day, server, ip, user)
)"""
ADD = ("INSERT OR REPLACE INTO attempts "
       "VALUES (?, ?, ?, ?, ?)")
OLD_DAYS = ("2027-03-18", "2027-03-19", "2027-03-20",
            "2027-03-21")


def rows(day, count):
    """count different made-up rows for one day."""
    servers = ("web01", "web02", "db01")
    users = ("root", "admin", "test", "deploy", "oracle")
    for n in range(count):
        ip = f"203.0.113.{n % 254 + 1}"
        user = users[n % 5]
        yield day, servers[n % 3], ip, user, n % 40 + 1


def main():
    if Path(DB).exists():
        print(f"{DB} is already there: delete it first")
        return
    db = sqlite3.connect(DB)
    db.execute("PRAGMA journal_mode=WAL")
    with db:
        db.execute(TABLE)
        for day in OLD_DAYS:
            db.executemany(ADD, rows(day, 250))
    db.close()
    print("made incidents.db: 1000 older incidents")


if __name__ == "__main__":
    main()

"""A practice app: saves today's rows, stays open."""
import sqlite3
import time
from pathlib import Path

from make_incidents import ADD, DB, rows

TODAY = "2027-03-22"


def save_today():
    db = sqlite3.connect(DB)
    with db:
        db.executemany(ADD, rows(TODAY, 500))
    return db           # still open, like a running app


if __name__ == "__main__":
    if not Path(DB).is_file():
        raise SystemExit("run make_incidents.py first")
    db = save_today()
    print("today's incidents saved; Ctrl+C to stop")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        db.close()

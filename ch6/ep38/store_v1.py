# Store a case in a database - Python for Defenders, chapter 6 (episode 38, first try)
import argparse
import sqlite3
import sys
from collections import Counter
from pathlib import Path

from watchdog import FAILED, read_log

DB = "incidents.db"
TABLE = """
CREATE TABLE IF NOT EXISTS attempts (
    day TEXT, server TEXT, ip TEXT,
    user TEXT, fails INTEGER,
    PRIMARY KEY (day, server, ip, user)
)"""


def count_case(case):
    counts = Counter()
    for path in sorted(case.rglob("auth.log")):
        server = path.parent.name
        for line in read_log(path):
            m = FAILED.search(line)
            if m:
                counts[server, m["ip"], m["user"]] += 1
    return counts


def save(db, day, counts):
    for (server, ip, user), fails in counts.items():
        db.execute(
            "INSERT OR REPLACE INTO attempts "
            f"VALUES ('{day}', '{server}', '{ip}',"
            f" '{user}', {fails})")


def main():
    parser = argparse.ArgumentParser(
        description="Store a case's failed logins in a database.")
    parser.add_argument("case", type=Path,
                        help="a case folder, named after its day")
    args = parser.parse_args()
    if not args.case.is_dir():
        print(f"No such folder: {args.case.as_posix()}", file=sys.stderr)
        return 2

    counts = count_case(args.case)
    db = sqlite3.connect(DB)
    with db:
        db.execute(TABLE)
        save(db, args.case.name, counts)
    db.close()
    print("day:   ", args.case.name)
    print("stored:", counts.total(), "failed logins")
    return 0


if __name__ == "__main__":
    sys.exit(main())

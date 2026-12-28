# Compare two days - Python for Defenders, chapter 6 (episode 38)
import argparse
import sqlite3
import sys
from pathlib import Path

DB = "incidents.db"
QUERY = """
SELECT ip, SUM(fails) FROM attempts
WHERE day = ?
GROUP BY ip"""


def compare(before, after, threshold):
    rows = []
    for ip in before | after:
        old = before.get(ip, 0)
        new = after.get(ip, 0)
        if max(old, new) < threshold:
            continue
        if old and new:
            note = "came back"
        elif new:
            note = "new"
        else:
            note = "gone"
        rows.append((new, old, ip, note))
    return sorted(rows, reverse=True)


def main():
    parser = argparse.ArgumentParser(
        description="Compare the failed logins of two stored days.")
    parser.add_argument("first", help="a day, like 2026-11-09")
    parser.add_argument("second", help="a later day")
    parser.add_argument("-t", "--threshold", type=int, default=5,
                        help="minimum failures to show (default: 5)")
    args = parser.parse_args()
    if not Path(DB).is_file():
        print(f"No {DB} here. Run store.py first.", file=sys.stderr)
        return 2

    db = sqlite3.connect(DB)
    before = dict(db.execute(QUERY, (args.first,)))
    after = dict(db.execute(QUERY, (args.second,)))
    db.close()
    print(f"IP ADDRESS        {args.first[5:]}   {args.second[5:]}")
    for new, old, ip, note in compare(before, after, args.threshold):
        print(f"{ip:<16} {old:>6}  {new:>6}  {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

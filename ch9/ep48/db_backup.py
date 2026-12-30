"""Back up a database while its app runs - episode 48."""
import sqlite3
import sys
from pathlib import Path


def count(db):
    query = "SELECT COUNT(*) FROM attempts"
    return db.execute(query).fetchone()[0]


def main(name="incidents.db", copy_name="backup.db"):
    print("backing up", name)
    if not Path(name).is_file() or name == copy_name:
        print("check the two names")
        return 2
    source = sqlite3.connect(name)
    target = sqlite3.connect(copy_name)
    before = count(source)
    source.backup(target)
    copied = count(target)
    target.close()
    source.close()
    print(f"in the app: {before}  in the copy: {copied}")
    return 0 if copied >= before else 1


if __name__ == "__main__":
    code = main(*sys.argv[1:])
    print("exit code:", code)
    sys.exit(code)

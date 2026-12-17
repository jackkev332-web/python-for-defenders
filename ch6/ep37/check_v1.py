# Check a case, first try - Python for Defenders, chapter 6 (episode 37)
import sys
from pathlib import Path

from seal import LIST, fingerprint


def check(case):
    lines = (case / LIST).read_text(encoding="utf-8").splitlines()
    good = 0
    for line in lines:
        saved, name = line.split("  ", 1)
        path = case / name
        if not path.is_file():
            print("MISSING", name)
        elif fingerprint(path) != saved:
            print("CHANGED", name)
        else:
            print("match  ", name)
            good = good + 1
    print(f"{good} of {len(lines)} files match")
    return 0 if good == len(lines) else 1


if __name__ == "__main__":
    sys.exit(check(Path(sys.argv[1])))

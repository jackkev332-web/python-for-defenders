# Check a sealed case - Python for Defenders, chapter 6 (episode 37)
import argparse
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


def main():
    parser = argparse.ArgumentParser(
        description="Check that a sealed case was not changed.")
    parser.add_argument("case", type=Path, help="the case folder")
    parser.add_argument("seal", help="the line you kept somewhere else")
    args = parser.parse_args()
    if not (args.case / LIST).is_file():
        print(f"No {LIST} in {args.case.as_posix()}", file=sys.stderr)
        return 2

    if fingerprint(args.case / LIST) != args.seal:
        print("CHANGED", LIST)
        print("This is not the list you sealed. Don't trust it.")
        return 1
    return check(args.case)


if __name__ == "__main__":
    sys.exit(main())

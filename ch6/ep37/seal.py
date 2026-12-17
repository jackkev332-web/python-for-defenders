# Seal a case - Python for Defenders, chapter 6 (episode 37)
import argparse
import hashlib
import sys
from pathlib import Path

LIST = "fingerprints.txt"


def fingerprint(path):
    with open(path, "rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def seal(case):
    lines = []
    for path in sorted(case.rglob("*")):
        if path.is_file() and path.name != LIST:
            name = path.relative_to(case).as_posix()
            lines.append(f"{fingerprint(path)}  {name}\n")
    text = "".join(lines)
    (case / LIST).write_bytes(text.encode())
    return len(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Save a fingerprint of every file in a case.")
    parser.add_argument("case", type=Path, help="the case folder")
    args = parser.parse_args()
    if not args.case.is_dir():
        print(f"No such folder: {args.case.as_posix()}", file=sys.stderr)
        return 2

    print(f"{seal(args.case)} fingerprints saved in {LIST}")
    print("Your seal. Keep it somewhere else:")
    print(fingerprint(args.case / LIST))
    return 0


if __name__ == "__main__":
    sys.exit(main())

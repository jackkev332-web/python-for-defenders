# Seal a case, first try - Python for Defenders, chapter 6 (episode 37)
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


if __name__ == "__main__":
    case = Path(sys.argv[1])
    print(f"{seal(case)} fingerprints saved in {LIST}")

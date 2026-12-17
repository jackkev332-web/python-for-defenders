"""Make server_logs/: one day of SYNTHETIC logs from two servers, for episode 36.
web01 was attacked, web02 had a quiet day. Every address is a documentation address (RFC 5737).
Needs practice_auth.log, quiet_auth.log and access.log next to it. Usage: python make_server_logs.py [folder]
"""
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).parent
LAST_WRITE = datetime(2026, 11, 9, 23, 59, 27, tzinfo=timezone.utc).timestamp()


def save(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="")
    os.utime(path, (LAST_WRITE, LAST_WRITE))   # as if the server wrote it last


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def make(root):
    save(root / "web01" / "access.log", read("access.log"))
    save(root / "web01" / "auth.log", read("practice_auth.log"))
    save(root / "web02" / "auth.log", read("quiet_auth.log").replace(" web01 ", " web02 "))


if __name__ == "__main__":
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "server_logs")
    make(folder)
    for log in sorted(folder.rglob("*.log")):
        print(log.as_posix())

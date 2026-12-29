# Make the practice case - Python for Defenders, chapter 7 (episode 41)
# Synthetic log lines and documentation addresses only.
# --strange adds one more failed login at the end.
import sys
from pathlib import Path

NAME = "<style>table{display:none}</style>"
LINE = ("2026-11-09T23:59:41.318204+00:00 "
        "web01 sshd[29114]: "
        f"Failed password for invalid user {NAME} "
        "from 203.0.113.9 port 50122 ssh2\n")


def main():
    source = Path("practice_auth.log")
    log = source.read_text(encoding="utf-8")
    if "--strange" in sys.argv:
        log += LINE
    path = Path("cases/2026-11-09/web01/auth.log")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(log, "utf-8", newline="\n")
    print(path.as_posix())


if __name__ == "__main__":
    main()

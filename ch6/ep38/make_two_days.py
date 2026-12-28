"""Make two case folders of SYNTHETIC logs, for episode 38: cases/2026-11-09 and cases/2026-11-10.

Day 1 is the case from episodes 36 and 37. On day 2 some attackers come back, and one failed login on web01 has a very
strange username. sshd writes the name the client sends (OpenSSH auth.c: "... for invalid user %.100s from %.200s port
%d ssh2"), quotes included. Every address is a documentation address (RFC 5737).
Needs practice_auth.log, quiet_auth.log and access.log next to it. Usage: python make_two_days.py [folder]
"""
import random
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from make_server_logs import make, read, save

DAY1, DAY2 = "2026-11-09", "2026-11-10"
ATTACKERS = {
    "203.0.113.45": (186, ["root", "admin", "ubuntu", "test", "oracle", "git"]),
    "198.51.100.23": (73, ["root", "admin", "backup"]),
    "203.0.113.9": (58, ["root"]),
}
OUR_USERS = {"root", "ubuntu", "git"}      # accounts that exist on the server
STRANGE_NAME = "x', 1), ('2026-11-10', 'web01', '192.0.2.10', 'root', 500) --"
assert len(STRANGE_NAME) <= 100            # sshd logs at most 100 characters of a username


def failed(user, ip, port):
    kind = "" if user in OUR_USERS else "invalid user "
    return f"Failed password for {kind}{user} from {ip} port {port} ssh2"


def second_day():
    rng = random.Random(38)
    start = datetime(2026, 11, 10, tzinfo=timezone.utc)
    events = []
    # our own people: the logins of day 1 at the same times, without the failed passwords
    for line in read("quiet_auth.log").splitlines():
        when, _, _, message = line.split(" ", 3)
        if "Failed password" not in message:
            events.append((datetime.fromisoformat(when) + timedelta(days=1), message))
    for ip, (tries, names) in ATTACKERS.items():
        when = start + timedelta(seconds=rng.randint(0, 60000))
        for _ in range(tries):
            when += timedelta(seconds=rng.randint(1, 40), microseconds=rng.randint(0, 999999))
            events.append((when, failed(rng.choice(names), ip, rng.randint(30000, 65000))))
    events.append((start + timedelta(hours=23, minutes=41, seconds=7, microseconds=318204),
                   failed(STRANGE_NAME, "203.0.113.45", 50122)))
    events.sort(key=lambda event: event[0])
    lines = []
    for when, message in events:
        program = "CRON" if "cron" in message else "sshd"
        lines.append(f"{when.isoformat(timespec='microseconds')} web01 {program}[{rng.randint(1000, 39999)}]: {message}\n")
    return "".join(lines)


def make_cases(root):
    make(root / DAY1)
    quiet = read("quiet_auth.log").replace(" web01 ", " web02 ").replace(DAY1, DAY2)
    save(root / DAY2 / "web01" / "auth.log", second_day())
    save(root / DAY2 / "web02" / "auth.log", quiet)


if __name__ == "__main__":
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "cases")
    make_cases(folder)
    for log in sorted(folder.rglob("*.log")):
        print(log.as_posix())

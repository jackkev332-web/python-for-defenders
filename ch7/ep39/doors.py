# Which doors are open? - Python for Defenders, chapter 7 (episode 39)
import socket
import sys

HOME = "127.0.0.1"    # this computer
DOORS = {
    "ssh": 2222,
    "telnet": 2323,
    "mail": 2525,
    "database": 3306,
    "website": 8080,
}
EXPECTED = {"ssh", "website"}


def is_open(port):
    with socket.socket() as knock:
        knock.settimeout(0.5)
        answer = knock.connect_ex((HOME, port))
    if answer == 0:
        return True
    return False


def main():
    surprises = 0
    print(len(DOORS), "doors on this computer")
    for name, port in DOORS.items():
        if not is_open(port):
            note = "closed"
        elif name in EXPECTED:
            note = "open"
        else:
            note = "OPEN, not on my list"
            surprises += 1
        print(f"{name:<9} {port:>5}  {note}")
    return 1 if surprises else 0


if __name__ == "__main__":
    sys.exit(main())

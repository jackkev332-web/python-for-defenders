# A practice server - Python for Defenders, chapter 7 (episode 39)
# It opens doors on this computer only. Stop it with Ctrl+C.
import socket
import sys
import threading
import time

HOME = "127.0.0.1"
RUNNING = {"ssh": 2222, "database": 3306, "website": 8080}


def answer(door):
    while True:
        try:
            visitor, _ = door.accept()
        except OSError:
            return              # the door was closed
        visitor.close()


def start(names, running=RUNNING):
    doors = []
    for name in names:
        door = socket.create_server((HOME, running[name]))
        threading.Thread(target=answer, args=(door,), daemon=True).start()
        doors.append(door)
    return doors


def main():
    names = sys.argv[1:] or list(RUNNING)
    unknown = set(names) - set(RUNNING)
    if unknown:
        print("Unknown:", ", ".join(sorted(unknown)), file=sys.stderr)
        return 2
    try:
        start(names)
    except OSError as error:
        print("Can't open a door:", error, file=sys.stderr)
        return 2
    print("practice server, on this computer only")
    for name in names:
        print(f"{name:<9} {RUNNING[name]:>5}  running")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    sys.exit(main())

# Change one log and put its date back (practice only) - Python for Defenders, chapter 6 (episode 37)
# It plays the attacker, on our own synthetic copy: every address is a documentation address (RFC 5737).
import os
import sys
from pathlib import Path

OLD, NEW = "203.0.113.45", "198.51.100.5"   # the attacker, and somebody else

path = Path(sys.argv[1])
before = path.stat()
text = path.read_text(encoding="utf-8")
path.write_text(text.replace(OLD, NEW), encoding="utf-8", newline="")
os.utime(path, ns=(before.st_atime_ns, before.st_mtime_ns))
print(f"{path.name}: changed")
print(f"{OLD} is now {NEW}")
print("the date is put back")

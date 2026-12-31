"""Our own test: type one code two times."""
import importlib
import sys

from codes import SECRET, code

check = importlib.import_module(sys.argv[1]).check

start = 1111111080  # a 30-second step begins here
first = code(SECRET, start // 30)
new = code(SECRET, start // 30 + 1)

print("who      code    answer   second")
for who, typed, second in [("alice", first, 2),
                           ("someone", first, 9),
                           ("someone", first, 35),
                           ("alice", new, 40)]:
    ok = check("alice", typed, start + second)
    answer = "welcome" if ok else "refused"
    print(f"{who:8} {typed}  {answer}  {second:>5}")

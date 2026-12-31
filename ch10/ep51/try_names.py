"""Test our own login: one account, many spellings."""
import importlib
import itertools
import sys

from users import add

login = importlib.import_module(sys.argv[1]).login
users = {}
add(users, "alice", "Summer2024!")

pairs = [(c, c.upper()) for c in "alice"]
names = ["".join(x) for x in itertools.product(*pairs)]

checked = 0
for name in names:
    for number in range(8):  # 8 wrong guesses each
        answer = login(users, name, f"wrong-{number}")
        if answer == "wrong":  # the password was checked
            checked += 1

print("our own test, on our own login")
print(f"spellings of alice: {len(names)}")
print(f"guesses checked:    {checked}")
answer = login(users, "alice", "Summer2024!")
print(f"alice, right password: {answer}")

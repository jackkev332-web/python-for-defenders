"""Lock an account after 5 wrong passwords."""
from users import check

LIMIT = 5
fails = {}


def login(users, name, password):
    name = name.casefold()  # used for both
    if fails.get(name, 0) >= LIMIT:
        return "locked"
    if check(users, name, password):
        fails.pop(name, None)
        return "welcome"
    fails[name] = fails.get(name, 0) + 1
    return "wrong"

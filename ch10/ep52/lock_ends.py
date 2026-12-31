"""Episode 51's challenge: a lock that ends."""
from users import check

LIMIT = 5
PAUSE = 15 * 60  # seconds
fails = {}  # name: (wrong tries, time of the last one)


def login(users, name, password, now):
    name = name.casefold()
    count, last = fails.get(name, (0, now))
    if now - last >= PAUSE:
        count = 0  # waited long enough: start again
    if count >= LIMIT:
        return "locked"
    if check(users, name, password):
        fails.pop(name, None)
        return "welcome"
    fails[name] = (count + 1, now)
    return "wrong"

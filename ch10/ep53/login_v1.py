"""The login of episode 51, now with a log."""
import logging

from users import check

LIMIT = 5
fails = {}
log = logging.getLogger("login")


def login(users, name, password):
    name = name.casefold()
    if fails.get(name, 0) >= LIMIT:
        log.warning("Locked login for %s", name)
        return "locked"
    if check(users, name, password):
        fails.pop(name, None)
        log.info("Login for %s", name)
        return "welcome"
    fails[name] = fails.get(name, 0) + 1
    log.warning("Failed login for %s", name)
    return "wrong"

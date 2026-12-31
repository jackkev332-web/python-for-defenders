"""The log gets only names that we already know."""
import logging

from users import check

LIMIT = 5
fails = {}
log = logging.getLogger("login")


def login(users, name, password):
    name = name.casefold()
    shown = "(unknown name)"
    if name in users:
        shown = name
    if fails.get(name, 0) >= LIMIT:
        log.warning("Locked login for %s", shown)
        return "locked"
    if check(users, name, password):
        fails.pop(name, None)
        log.info("Login for %s", shown)
        return "welcome"
    fails[name] = fails.get(name, 0) + 1
    log.warning("Failed login for %s", shown)
    return "wrong"

"""A salt and a slow fingerprint, never the password."""
import hashlib
import hmac
import secrets

N, R, P = 2**17, 8, 1  # OWASP's minimum for scrypt
MEMORY = 256 * 1024 * 1024  # Python's default is lower
NOBODY = {"salt": "00" * 16, "key": "00" * 64}


def fingerprint(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt,
                          n=N, r=R, p=P, maxmem=MEMORY)


def add(users, name, password):
    salt = secrets.token_bytes(16)
    key = fingerprint(password, salt)
    users[name] = {"salt": salt.hex(), "key": key.hex()}


def check(users, name, password):
    entry = users.get(name, NOBODY)
    salt = bytes.fromhex(entry["salt"])
    key = fingerprint(password, salt)
    saved = bytes.fromhex(entry["key"])
    same = hmac.compare_digest(key, saved)
    return same and name in users

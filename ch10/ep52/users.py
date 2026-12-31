"""A salt, a slow fingerprint, and the settings used."""
import hashlib
import hmac
import secrets

N, R, P = 2**17, 8, 1  # OWASP's minimum for scrypt
MEMORY = 256 * 1024 * 1024
NOBODY = {"salt": "00" * 16, "key": "00" * 64,
          "n": N, "r": R, "p": P}


def fingerprint(password, salt, n=N, r=R, p=P):
    return hashlib.scrypt(password.encode(), salt=salt,
                          n=n, r=r, p=p, maxmem=MEMORY)


def add(users, name, password, n=N):
    salt = secrets.token_bytes(16)
    key = fingerprint(password, salt, n)
    entry = {"salt": salt.hex(), "key": key.hex(),
             "n": n, "r": R, "p": P}
    users[name.casefold()] = entry  # one spelling


def check(users, name, password):
    entry = users.get(name, NOBODY)
    salt = bytes.fromhex(entry["salt"])
    key = fingerprint(password, salt, entry["n"],
                      entry["r"], entry["p"])
    saved = bytes.fromhex(entry["key"])
    same = hmac.compare_digest(key, saved)
    return same and name in users

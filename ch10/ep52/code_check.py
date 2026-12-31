"""A code works once for an account."""
import hmac

from codes import SECRET, code

SECRETS = {"alice": SECRET}
used = set()  # (name, step) pairs that already logged in


def check(name, typed, now):
    step = int(now) // 30
    right = code(SECRETS[name], step)
    if not hmac.compare_digest(typed.encode(),
                               right.encode()):
        return False
    if (name, step) in used:
        return False  # right, but not new
    used.add((name, step))
    return True

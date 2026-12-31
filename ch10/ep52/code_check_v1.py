"""First try: is it the code for right now?"""
import hmac

from codes import SECRET, code

SECRETS = {"alice": SECRET}


def check(name, typed, now):
    step = int(now) // 30
    right = code(SECRETS[name], step)
    return hmac.compare_digest(typed.encode(),
                               right.encode())

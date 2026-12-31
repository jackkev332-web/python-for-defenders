"""Episode 52's challenge: remember used codes."""
import hmac
from pathlib import Path

from codes import SECRET, code

SECRETS = {"alice": SECRET}
USED = Path("used.txt")  # one used step on each line


def check(name, typed, now):
    step = int(now) // 30
    right = code(SECRETS[name], step)
    if not hmac.compare_digest(typed.encode(),
                               right.encode()):
        return False
    key = f"{name} {step}"
    if USED.exists():
        if key in USED.read_text().splitlines():
            return False  # used before
    with USED.open("a") as file:
        file.write(key + "\n")
    return True

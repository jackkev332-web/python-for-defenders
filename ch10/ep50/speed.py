"""How many guesses can one processor core make?"""
import hashlib
import time

from users import fingerprint


def fast_one(word):
    hashlib.sha256(word.encode()).digest()


def slow_one(word):
    fingerprint(word, b"0" * 16)


def in_one_second(try_one):
    count, start = 0, time.perf_counter()
    while time.perf_counter() - start < 1.0:
        try_one(f"guess{count}")
        count += 1
    return count


print("guesses in one second, one core:")
print(f"SHA-256         {in_one_second(fast_one):>11,}")
print(f"scrypt (OWASP)  {in_one_second(slow_one):>11,}")

"""OWASP's scrypt settings, copied into Python."""
import hashlib

hashlib.scrypt(b"Summer2024!", salt=b"0" * 16,
               n=2**17, r=8, p=1)
print("done")

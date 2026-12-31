"""The 6-digit code: a shared secret and the time."""
import hashlib
import hmac
import struct

SECRET = b"12345678901234567890"  # RFC 6238's test key


def code(secret, step):  # step = seconds // 30
    msg = struct.pack(">Q", step)
    mac = hmac.new(secret, msg, hashlib.sha1).digest()
    at = mac[-1] & 0x0F  # which 4 bytes to take
    number = struct.unpack(">I", mac[at:at + 4])[0]
    number &= 0x7FFFFFFF
    return f"{number % 1_000_000:06}"

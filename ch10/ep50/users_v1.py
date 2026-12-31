"""First try: store a fingerprint, not the password."""
import hashlib

people = {"alice": "Summer2024!", "bob": "Summer2024!"}
stored = {}
for name, password in people.items():
    data = password.encode()
    stored[name] = hashlib.sha256(data).hexdigest()

print("what goes into the file:")
for name, value in stored.items():
    print(f"{name:6} {value[:24]}...")
same = stored["alice"] == stored["bob"]
print("same value for both:", same)

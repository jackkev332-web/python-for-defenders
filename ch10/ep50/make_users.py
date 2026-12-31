"""Two practice users who picked the same password."""
import json
from pathlib import Path

from users import add

users = {}
add(users, "alice", "Summer2024!")
add(users, "bob", "Summer2024!")
text = json.dumps(users, indent=1)
Path("users.json").write_text(text)

print("what goes into users.json:")
for name, entry in users.items():
    salt, key = entry["salt"][:8], entry["key"][:12]
    print(f"{name:6} salt {salt}...  key {key}...")
same = users["alice"]["key"] == users["bob"]["key"]
print("same key for both:", same)

"""Try the login with practice names and passwords."""
import json
from pathlib import Path

from users import check

users = json.loads(Path("users.json").read_text())
tries = [("alice", "Summer2024!"),
         ("alice", "summer2024"),
         ("carol", "Summer2024!")]

print("name   typed        answer")
for name, password in tries:
    answer = "wrong name or password"
    if check(users, name, password):
        answer = "welcome"
    print(f"{name:6} {password:12} {answer}")

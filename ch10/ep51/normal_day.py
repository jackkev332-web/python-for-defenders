"""A normal day: one typo, then the right password."""
from login import fails, login
from users import add

users = {}
add(users, "alice", "Summer2024!")

print("name    typed         answer")
for name, password in [("Alice", "summer2024!"),
                       ("alice", "Summer2024!")]:
    answer = login(users, name, password)
    print(f"{name:7} {password:13} {answer}")
left = fails.get("alice", 0)
print("wrong tries kept for alice:", left)

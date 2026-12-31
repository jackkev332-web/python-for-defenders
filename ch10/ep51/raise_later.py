"""Episode 50's challenge: the settings travel along."""
from users import add, check

users = {}
add(users, "alice", "Summer2024!", n=2**14)  # long ago
add(users, "bob", "Summer2024!")  # today

print("name   n        right password")
for name, entry in users.items():
    answer = check(users, name, "Summer2024!")
    print(f"{name:6} {entry['n']:<8} {answer}")

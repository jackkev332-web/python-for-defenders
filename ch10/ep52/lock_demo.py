"""Five wrong passwords, then the right one, later."""
from lock_ends import login
from users import add

users = {}
add(users, "alice", "Summer2024!")
for second in range(5):  # five wrong ones at the start
    login(users, "alice", "wrong", now=second)

print("minutes later   right password")
for minutes in (1, 14, 16):
    answer = login(users, "alice", "Summer2024!",
                   now=minutes * 60)
    print(f"{minutes:>7}         {answer}")

"""A made-up day at our login, and what it wrote."""
import importlib
import logging
import sys
from pathlib import Path

from users import add

LOG = Path("login.log")
LOG.unlink(missing_ok=True)  # start a new day
logging.basicConfig(filename=LOG, encoding="utf-8",
                    format="%(levelname)s %(message)s",
                    level=logging.INFO)
login = importlib.import_module(sys.argv[1]).login

users = {}
add(users, "alice", "tiger-lamp-41")

# the password typed into the name box, by mistake
login(users, "tiger-lamp-41", "")
login(users, "alice", "tiger-lamp-41")
# someone else starts guessing
login(users, "admin", "123456")
login(users, "root", "toor")
for guess in ("123456", "password", "qwerty",
              "letmein", "alice1", "iloveyou"):
    login(users, "alice", guess)

print("--- login.log ---")
print(LOG.read_text(encoding="utf-8"), end="")

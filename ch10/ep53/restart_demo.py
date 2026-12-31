"""Use a code, restart the program, try it again."""
import subprocess
import sys
from pathlib import Path

Path("used.txt").unlink(missing_ok=True)  # start fresh

ASK = ("from used_codes import check;"
       "print(check('alice', '081804', 1111111082))")

for run in ("first run", "after a restart"):
    done = subprocess.run([sys.executable, "-c", ASK],
                          capture_output=True, text=True,
                          check=True)
    ok = done.stdout.strip() == "True"
    print(f"{run:16} {'welcome' if ok else 'refused'}")

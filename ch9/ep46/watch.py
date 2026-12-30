"""Last challenge: leave a note if a check fails."""
import subprocess
import sys
from pathlib import Path

note = Path("ALERT.txt")
print("running", *sys.argv[1:])
run = subprocess.run([sys.executable, *sys.argv[1:]],
                     capture_output=True, text=True)

if run.returncode == 0:
    note.unlink(missing_ok=True)
    print("all clear")
else:
    said = run.stdout + run.stderr
    note.write_text(said, encoding="utf-8")
    code = run.returncode
    print("ALERT: exit code", code, "- see", note)

sys.exit(run.returncode)

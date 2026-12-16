# What is in the case? - Python for Defenders, chapter 6 (episode 36)
import sys
from datetime import datetime, timezone
from pathlib import Path

case = Path(sys.argv[1])
print(f"{'FILE':<18}{'LINES':>6}  LAST CHANGED (UTC)")
for path in sorted(case.rglob("*")):
    if path.is_file():
        name = path.relative_to(case).as_posix()
        lines = len(path.read_text(encoding="utf-8").splitlines())
        changed = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
        print(f"{name:<18}{lines:>6}  {changed:%Y-%m-%d %H:%M}")

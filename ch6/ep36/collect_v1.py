# Evidence collector, first try - Python for Defenders, chapter 6 (episode 36)
import shutil
import sys
from pathlib import Path

source = Path(sys.argv[1])
case = Path(sys.argv[2])

case.mkdir(parents=True)
copied = 0
for path in sorted(source.rglob("*.log")):
    target = case / path.name
    shutil.copy(path, target)
    print("copied", path.as_posix())
    copied = copied + 1
print(f"{copied} files copied to {case.as_posix()}")

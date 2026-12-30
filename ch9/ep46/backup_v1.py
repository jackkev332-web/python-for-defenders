"""Back up a folder, first try - episode 46."""
import sys
import zipfile
from pathlib import Path

folder, target = Path(sys.argv[1]), sys.argv[2]

with zipfile.ZipFile(target, "w") as zf:
    for path in folder.glob("*"):
        zf.write(path, path.name)

print("testing", target)
with zipfile.ZipFile(target) as zf:
    if zf.testzip() is None:
        print("backup OK:", len(zf.namelist()), "saved")

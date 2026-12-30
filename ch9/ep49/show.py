"""List the files in a folder."""
import sys
from pathlib import Path

folder = Path(sys.argv[1])
print("files in", folder)
for path in sorted(folder.rglob("*")):
    if path.is_file():
        print(path.relative_to(folder).as_posix())

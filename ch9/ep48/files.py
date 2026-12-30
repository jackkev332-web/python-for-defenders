"""Which files belong to a database?"""
import sys
from pathlib import Path

name = sys.argv[1]
print("files for", name)
for path in sorted(Path(".").glob(name + "*")):
    size = path.stat().st_size
    print(f"{path.name:18}{size:>7} bytes")

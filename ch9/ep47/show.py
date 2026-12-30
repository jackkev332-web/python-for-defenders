"""Which of the stored backups still hold the orders?"""
import zipfile
from pathlib import Path

found = sorted(Path("backups").glob("*.zip"))
have = 0
print("what the backups hold:")
for path in found:
    with zipfile.ZipFile(path) as zf:
        inside = zf.namelist()
    print(f"{path.name}  {len(inside)} files")
    if "data/orders.csv" in inside:
        have += 1
print("with the orders:", have, "of", len(found))

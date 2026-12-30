"""First try: unzip the backup over the folder."""
import zipfile
from pathlib import Path

shop = Path("shop")
print("restoring shop.zip over shop")
with zipfile.ZipFile("shop.zip") as zf:
    zf.extractall(shop)
    names = zf.namelist()
    good = 0
    for name in names:
        if (shop / name).read_bytes() == zf.read(name):
            good += 1
print(good, "of", len(names), "files match the backup")

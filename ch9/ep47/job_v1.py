"""Nightly backup, keeps the newest 3: first try."""
import sys
from datetime import date
from pathlib import Path

from backup import check, files_in, save

SHOP, STORE = Path("shop"), Path("backups")
KEEP = 3


def night(day):
    files = files_in(SHOP)
    if not files:
        print(f"{day}: nothing to back up")
        return 2
    target = STORE / f"shop-{day}.zip"
    save(files, target)
    good = check(files, target)
    print(f"{day}: {good} of {len(files)} files")
    if good < len(files):
        return 1
    backups = sorted(STORE.glob("shop-*.zip"))
    for old in backups[:-KEEP]:
        when = old.stem.removeprefix("shop-")
        old.unlink()
        print("  deleted", when)
    return 0


if __name__ == "__main__":
    days = sys.argv[1:] or [date.today().isoformat()]
    STORE.mkdir(exist_ok=True)
    print("nightly backup of", SHOP)
    code = max([night(day) for day in days])
    print("exit code:", code)
    sys.exit(code)

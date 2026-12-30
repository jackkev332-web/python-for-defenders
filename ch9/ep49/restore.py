"""Restore a backup into a new folder, then compare."""
import sys
import zipfile
from datetime import date
from pathlib import Path

from restore_page import write


def files_in(folder):
    files = {}
    for path in sorted(folder.rglob("*")):
        if path.is_file():
            name = path.relative_to(folder).as_posix()
            files[name] = path.read_bytes()
    return files


def compare(saved, live):
    rows = []
    for name in sorted(saved.keys() | live.keys()):
        if name not in live:
            rows.append(("gone", name))
        elif name not in saved:
            rows.append(("added", name))
        elif saved[name] == live[name]:
            continue
        else:
            rows.append(("changed", name))
    return rows


def try_restore(backup, folder, target):
    if not backup.is_file() or not folder.is_dir():
        return 2, "check the two names", []
    if target.is_file() or any(target.glob("*")):
        return 2, f"{target} already has files", []
    try:
        with zipfile.ZipFile(backup) as zf:
            names = [n for n in zf.namelist()
                     if not n.endswith("/")]
            zf.extractall(target)
            saved = files_in(target)
            good = sum(saved.get(n) == zf.read(n)
                       for n in names)
    except (OSError, zipfile.BadZipFile):
        return 2, "the backup can't be read", []
    if not names:
        return 2, "the backup holds no files", []
    rows = compare(saved, files_in(folder))
    code = 1 if rows or good < len(names) else 0
    summary = f"{good} of {len(names)} files came back"
    return code, summary, rows


def main(backup, folder, target=None):
    day = date.today().isoformat()
    target = Path(target or f"restored_{day}")
    print("restore test:", backup, "into", target)
    code, summary, rows = try_restore(
        Path(backup), Path(folder), target)
    print(summary)
    for what, name in rows:
        print(f"{what:8}{name}")
    if code == 0:
        print(folder, "is the same as the backup")
    write("restore_test.html", day, code, summary, rows)
    print("exit code:", code)
    return code


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))

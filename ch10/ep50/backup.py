"""Back up a folder and check that nothing is missing."""
import sys
import zipfile
from pathlib import Path


def files_in(folder):
    found = sorted(folder.rglob("*"))
    return {p.relative_to(folder).as_posix(): p
            for p in found if p.is_file()}


def save(files, target):
    with zipfile.ZipFile(target, "w") as zf:
        for name, path in files.items():
            zf.write(path, name)


def check(files, target):
    good = 0
    with zipfile.ZipFile(target) as zf:
        saved = set(zf.namelist())
        for name, path in files.items():
            if name not in saved:
                print("MISSING  ", name)
            elif zf.read(name) == path.read_bytes():
                good += 1
            else:
                print("DIFFERENT", name)
    return good


def main(folder, target):
    print("backing up", folder)
    files = files_in(folder)
    if not files:
        print("no files in", folder)
        return 2
    save(files, target)
    good = check(files, target)
    total = len(files)
    print(good, "of", total, "files are in the backup")
    return 0 if good == len(files) else 1


if __name__ == "__main__":
    code = main(Path(sys.argv[1]), sys.argv[2])
    print("exit code:", code)
    sys.exit(code)

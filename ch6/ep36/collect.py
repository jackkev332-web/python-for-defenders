# Evidence collector - Python for Defenders, chapter 6 (episode 36)
import argparse
import shutil
import sys
from pathlib import Path


def collect(source, case):
    case.mkdir(parents=True)
    copied = []
    for path in sorted(source.rglob("*.log")):
        target = case / path.relative_to(source)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
        copied.append(target)
    return copied


def main():
    parser = argparse.ArgumentParser(
        description="Copy a day's logs into one case folder.")
    parser.add_argument("source", help="the folder with the logs")
    parser.add_argument("case", help="the new case folder")
    args = parser.parse_args()

    source = Path(args.source)
    case = Path(args.case)
    if not source.is_dir():
        print(f"No such folder: {source.as_posix()}", file=sys.stderr)
        return 2
    try:
        copied = collect(source, case)
    except FileExistsError:
        print(f"{case.as_posix()} already exists. Nothing copied.",
              file=sys.stderr)
        return 2
    for target in copied:
        print("saved", target.as_posix())
    in_case = sum(p.is_file() for p in case.rglob("*"))
    print(f"{len(copied)} files copied, {in_case} files in the case")
    return 0


if __name__ == "__main__":
    sys.exit(main())

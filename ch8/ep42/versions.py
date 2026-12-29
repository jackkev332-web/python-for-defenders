# Are my packages patched?
# Python for Defenders, chapter 8 (episode 42)
import sys
from pathlib import Path


def read_versions(path):
    versions = {}
    text = Path(path).read_text(encoding="utf-8")
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if "==" in line:
            name, version = line.split("==")
            versions[name.lower()] = version
        elif line:
            print("can't read:", line)
    return versions


def numbers(version):
    parts = version.split(".")
    return tuple(int(part) for part in parts)


def main():
    have = read_versions("packages.txt")
    fixed = read_versions("fixed_in.txt")
    old = 0
    print("package             installed  result")
    for name, version in have.items():
        if name not in fixed:
            result = "not on my list"
        elif numbers(version) >= numbers(fixed[name]):
            result = "ok"
        else:
            result = f"UPDATE: {fixed[name]}"
            old += 1
        print(f"{name:20}{version:11}{result}")
    print(f"{old} of {len(have)} need an update")
    return 1 if old else 0


if __name__ == "__main__":
    sys.exit(main())

"""Last challenge: find every venv in a folder."""
import sys
from pathlib import Path


def environments(folder):
    found = Path(folder).glob("**/pyvenv.cfg")
    return sorted(cfg.parent for cfg in found)


if __name__ == "__main__":
    print("environments found:")
    for env in environments(sys.argv[1]):
        print(env)

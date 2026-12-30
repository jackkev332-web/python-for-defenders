"""Check the packages of the environment you name."""
import sys
from importlib.metadata import distributions
from pathlib import Path

from ask import ask, on_pypi, summary


def installed(folder):
    sites = Path(folder).glob("**/site-packages")
    places = [str(site) for site in sites]
    if not places:
        sys.exit(f"no site-packages in {folder}")
    print("reading:", *places)
    found = distributions(path=places)
    return sorted((d.name, d.version) for d in found)


def report(packages):
    if not packages:
        sys.exit("no packages found, nothing checked")
    bad = 0
    print("package    version  answer")
    for name, version in packages:
        records = ask(name, version)
        if records:
            answer = summary(records)
            bad += 1
        elif on_pypi(name, version):
            answer = "none known"
        else:
            answer = "NOT ON PyPI"
            bad += 1
        print(f"{name:11}{version:9}{answer}")
    print(f"checked {len(packages)}, need a look: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("use: python check.py FOLDER")
    sys.exit(report(installed(sys.argv[1])))

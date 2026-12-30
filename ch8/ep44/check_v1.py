"""Check the packages Python says are installed."""
import sys
from importlib.metadata import distributions

from ask import ask, on_pypi, summary


def installed():
    found = distributions()
    return sorted((d.name, d.version) for d in found)


def report(packages):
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
    sys.exit(report(installed()))

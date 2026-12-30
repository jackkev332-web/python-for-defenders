"""Ask a public database about each package in a list."""
import json
import sys
from urllib.request import urlopen

OSV = "https://api.osv.dev/v1/query"
RANK = ["LOW", "MODERATE", "HIGH", "CRITICAL"]


def read_list(path):
    for line in open(path, encoding="utf-8"):
        line = line.split("#")[0].strip()
        if line:
            yield line.split("==")


def ask(name, version):
    package = {"name": name, "ecosystem": "PyPI"}
    question = {"package": package, "version": version}
    body = json.dumps(question).encode()
    with urlopen(OSV, body, timeout=30) as reply:
        return json.load(reply).get("vulns", [])


def summary(records):
    numbers = set()
    levels = []
    for record in records:
        also = record.get("aliases", [])
        cves = [a for a in also if a.startswith("CVE-")]
        numbers.add(cves[0] if cves else record["id"])
        extra = record.get("database_specific", {})
        if extra.get("severity") in RANK:
            levels.append(extra["severity"])
    worst = max(levels, key=RANK.index, default="?")
    return f"{len(numbers)} known, worst {worst}"


def main():
    args = sys.argv[1:]
    path = args[0] if args else "packages.txt"
    flagged = 0
    print("package    version  answer")
    for name, version in read_list(path):
        records = ask(name, version)
        if records:
            answer = summary(records)
            flagged += 1
        else:
            answer = "ok"
        print(f"{name:11}{version:9}{answer}")
    print(f"with problems: {flagged}")
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main())

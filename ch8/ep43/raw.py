"""The database's answer, exactly as it arrives."""
import json
from urllib.request import urlopen

OSV = "https://api.osv.dev/v1/query"
ASKED = [("yaml", "5.3.1"), ("six", "1.16.0")]

print("name  version  raw answer")
for name, version in ASKED:
    package = {"name": name, "ecosystem": "PyPI"}
    question = {"package": package, "version": version}
    body = json.dumps(question).encode()
    with urlopen(OSV, body, timeout=30) as reply:
        raw = reply.read().decode()
    print(f"{name:6}{version:9}{raw}")

"""Episode 7's watchdog, reading our login's log."""
import html
from pathlib import Path

STYLE = """<meta charset="utf-8">
<style>
body { font: 28px system-ui, sans-serif; margin: 24px }
table { border-collapse: collapse }
td, th { border: 1px solid #999; padding: 4px 18px }
</style>
"""


def read_log(path):
    with open(path, encoding="utf-8") as log:
        return log.read().splitlines()


def count_by_name(lines):
    counts = {}
    for line in lines:
        if "Failed login for " in line:
            name = line.split(" for ", 1)[1]
            counts[name] = counts.get(name, 0) + 1
    return counts


counts = count_by_name(read_log("login.log"))
print("name            failed")
rows = ""
for name in sorted(counts, key=counts.get, reverse=True):
    note = "guessing?" if counts[name] >= 5 else ""
    print(f"{name:16}{counts[name]:>6}  {note}".rstrip())
    rows += (f"<tr><td>{html.escape(name)}</td>"
             f"<td>{counts[name]}</td>"
             f"<td>{note}</td></tr>\n")

head = "<tr><th>name</th><th>failed</th><th></th></tr>\n"
page = (STYLE + "<h1>Failed logins</h1>\n<table>\n"
        + head + rows + "</table>\n")
Path("report.html").write_text(page, encoding="utf-8")

# One report page - Python for Defenders, chapter 7 (episode 41)
import html
import sqlite3
import sys
from collections import Counter
from pathlib import Path

from doors import DOORS, EXPECTED, is_open
from settings import WANTED, read_settings

STYLE = """<style>
body { font: 20px system-ui, sans-serif;
       margin: 12px 24px; display: flex;
       flex-wrap: wrap; gap: 0 40px }
h1, section:first-of-type { width: 100% }
h1 { font-size: 28px; margin: 4px 0 }
h2 { font-size: 22px; margin: 12px 0 6px }
table { border-collapse: collapse }
td, th { border: 1px solid #999; padding: 2px 12px;
         text-align: left }
</style>"""


def attacks(day):
    tries, names = Counter(), {}
    query = ("SELECT ip, user, fails "
             "FROM attempts WHERE day = ?")
    db = sqlite3.connect("incidents.db")
    for ip, user, fails in db.execute(query, (day,)):
        tries[ip] += fails
        names.setdefault(ip, set()).add(user)
    db.close()
    return [(ip, count, ", ".join(sorted(names[ip])))
            for ip, count in tries.most_common()
            if count >= 5]


def doors():
    rows = []
    for name, port in DOORS.items():
        if is_open(port):
            note = "ok"
            if name not in EXPECTED:
                note = "not on my list"
            rows.append((name, port, note))
    return rows


def logins():
    found = read_settings("sshd_config")
    return [(name, found[name.lower()], wanted)
            for name, wanted in WANTED.items()]


def row(tag, values):
    cells = ""
    for value in values:
        text = html.escape(str(value))
        cells += f"<{tag}>{text}</{tag}>"
    return f"<tr>{cells}</tr>\n"


def table(title, head, rows):
    body = "".join(row("td", r) for r in rows)
    top = row("th", head)
    inner = f"<table>\n{top}{body}</table>"
    return (f"<section><h2>{title}</h2>\n"
            f"{inner}</section>\n")


def main():
    day = sys.argv[1]
    page = "<!doctype html>\n<meta charset='utf-8'>\n"
    page += STYLE + "\n"
    page += f"<h1>Server report, {day}</h1>\n"

    head = ("IP address", "tries", "names tried")
    page += table("Failed logins", head, attacks(day))
    head = ("door", "port", "note")
    page += table("Open doors", head, doors())
    head = ("setting", "now", "wanted")
    page += table("SSH logins", head, logins())

    out = Path("report.html")
    out.write_text(page, encoding="utf-8")
    print("report.html written for", day)


if __name__ == "__main__":
    main()

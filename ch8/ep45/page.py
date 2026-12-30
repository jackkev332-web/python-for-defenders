"""The report page, built as in episode 41."""
import html
from datetime import datetime
from pathlib import Path

STYLE = """<style>
body { font: 22px system-ui, sans-serif;
       margin: 12px 24px }
h1 { font-size: 30px; margin: 4px 0 }
h2 { font-size: 21px; margin: 14px 0 2px }
p { margin: 4px 0 }
.status { font-size: 30px; font-weight: bold;
          padding: 8px 14px; border: 3px solid }
.ok { color: #0a6b2d; background: #e3f6e8 }
.bad { color: #9b1c1c; background: #fdeaea }
.warn { color: #7a4d00; background: #fff3d6 }
table { border-collapse: collapse }
td { border: 1px solid #999; padding: 2px 12px }
</style>"""


def row(values):
    cells = ""
    for value in values:
        cells += f"<td>{html.escape(str(value))}</td>"
    return f"<tr>{cells}</tr>\n"


def write(status, colour, sections):
    made = f"{datetime.now():%Y-%m-%d %H:%M}"
    page = "<!doctype html>\n<meta charset='utf-8'>\n"
    page += STYLE + "\n<h1>Package report</h1>\n"
    page += f"<p class='status {colour}'>{status}</p>\n"
    page += f"<p>made {made}</p>\n"
    for env, count, rows in sections:
        page += f"<h2>{html.escape(str(env))}</h2>\n"
        page += f"<p>{count} packages</p>\n"
        body = "".join(row(r) for r in rows)
        page += f"<table>\n{body}</table>\n"
    out = Path("report.html")
    out.write_text(page, encoding="utf-8")

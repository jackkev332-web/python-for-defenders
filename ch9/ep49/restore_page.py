"""Write the restore test as a page you can show."""
import html
from pathlib import Path

STYLE = ("body{font:30px sans-serif;margin:32px}"
         "h1{padding:24px;color:#fff;border-radius:12px}"
         ".c0{background:#1b7f3b}"
         ".c1{background:#b3261e}"
         ".c2{background:#8a5a00}")
NOTES = {0: "The folder is the same as the backup.",
         1: "The folder is not the same as the backup:",
         2: "Nothing was compared."}


def write(path, day, code, summary, rows):
    head = "Restore tested" if code < 2 else "NOT tested"
    items = "".join(
        f"<li><b>{what}</b> {html.escape(name)}</li>"
        for what, name in rows)
    text = ("<meta charset='utf-8'>"
            f"<title>{head}</title>"
            f"<style>{STYLE}</style>"
            f"<h1 class='c{code}'>{head} {day}</h1>"
            f"<p>{html.escape(summary)}</p>"
            f"<p>{NOTES[code]}</p><ul>{items}</ul>")
    Path(path).write_text(text, encoding="utf-8")

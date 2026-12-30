# Episode 45 — All clear, nothing checked

Python for Defenders · Chapter 8: Keep it patched (Beginner)

Video: coming soon

## Try it on your own projects

- `python report.py FOLDER` finds every `venv` environment below that folder, checks it, and writes
  `report.html` where you run it.
- No environment handy? `python -m venv projects/demo/.venv` makes one (it holds only pip).
- `python offline.py report.py FOLDER` runs it with the database unreachable, to see what your report says then.
- `python report_v1.py FOLDER` is the first try, the one that says all clear when it cannot check.
- Exit code: 0 everything checked and nothing found, 1 problems, 2 something was not checked.
- The script sends package names and versions to two public services: api.osv.dev and pypi.org.
- `none known` means nothing is listed yet, not that the package is safe.

In the video the apps are practice ones: their environments hold only name and version labels, no package code.
The counts grow as new problems are published, so yours will differ.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python report.py projects`
- macOS / Linux: `python3 report.py projects`

Expected output:

```
reading: projects\blog\.venv\Lib\site-packages
reading: projects\shop\.venv\Lib\site-packages
3 with problems, 0 not checked
exit code: 1
```

## Files

- `report.py`
- `report_v1.py`
- `look.py`
- `ask.py`
- `check.py`
- `find.py`
- `page.py`
- `offline.py`

## Challenge

Run the report on a schedule, and get told when the exit code is not 0.

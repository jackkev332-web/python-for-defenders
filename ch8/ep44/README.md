# Episode 44 — Which Python did you check?

Python for Defenders · Chapter 8: Keep it patched (Beginner)

Video: coming soon

## Try it on your own environment

- No environment in this folder yet? `python -m venv .venv` makes one (it holds only pip), or give
  the folder of one you already have.
- `python check.py FOLDER` reads the environment in that folder, whichever Python runs the script.
- `python check_v1.py` is the first try: it lists the packages of the Python that runs it.
- On macOS or Linux an environment's own Python is `.venv/bin/python` (Windows: `.venv\Scripts\python`).
- The script sends package names and versions to two public services: api.osv.dev and pypi.org.
- `none known` means nothing is listed yet, not that the package is safe.

In the video the environments are practice ones: they hold only name and version labels, no package code.
The counts grow as new problems are published, so yours will differ.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python check.py .venv`
- macOS / Linux: `python3 check.py .venv`

Expected output:

```
reading: .venv\Lib\site-packages
package    version  answer
PyYAML     5.3.1    1 known, worst CRITICAL
pillow     9.5.0    56 known, worst CRITICAL
requests   2.31.0   3 known, worst MODERATE
checked 3, need a look: 3
```

## Files

- `check.py`
- `check_v1.py`
- `ask.py`
- `freeze.py`
- `empty.py`

## Challenge

Find the venv environments in your projects folder. Each has a pyvenv.cfg file.

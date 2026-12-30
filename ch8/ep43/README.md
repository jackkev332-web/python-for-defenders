# Episode 43 — An empty answer is not safe

Python for Defenders · Chapter 8: Keep it patched (Beginner)

Video: coming soon

## Good to know

- The script sends your package names and versions to two public services: api.osv.dev and pypi.org.
- `python ask.py packages_fixed.txt` checks the list with the real package names.
- `python ask_v1.py` is the first try: it says ok for names the database has never heard of.
- `none known` means nothing is listed yet, not that the package is safe.
- A name can exist and still be the wrong one (`jwt` is not `PyJWT`). Take names from `pip freeze`.
- Lists made with PowerShell's `>` can't be read: use `cmd /c "pip freeze > packages.txt"`.
- For a real environment use a tool such as pip-audit.

The counts grow as new problems are published, so yours will differ.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python ask.py`
- macOS / Linux: `python3 ask.py`

Expected output:

```
package    version  answer
yaml       5.3.1    NOT ON PyPI
PIL        9.5.0    NOT ON PyPI
jwt        2.3.0    NOT ON PyPI
requests   2.31.0   3 known, worst MODERATE
six        1.16.0   none known
with problems: 1, not checked: 3
```

## Files

- `ask.py`
- `ask_v1.py`
- `packages.txt`
- `packages_fixed.txt`
- `raw.py`
- `same.py`

## Challenge

Let Python print the list itself, with importlib.metadata.

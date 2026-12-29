# Episode 42 — Are your packages patched?

Python for Defenders · Chapter 8: Keep it patched (Beginner)

Video: coming soon

## Try it on your own list

- `pip freeze > packages.txt` saves the packages of the environment you are in (it replaces the practice list).
- In Windows PowerShell type `cmd /c "pip freeze > packages.txt"` instead: PowerShell's own `>` writes a file
  this script can't read.
- Names are matched ignoring capitals only, so write them as `pip freeze` prints them.
- Add a line to `fixed_in.txt` for each known problem you care about.
- `python versions_v1.py` is the first try: it calls two old packages ok.

## Good to know

- `ok` covers only the problems on your list. For a real check use a tool such as pip-audit.
- `numbers()` stops on versions with letters (2.0.0rc1) and says 2.0 is older than 2.0.0. `packaging.version.Version` handles both.
- This looks at Python packages only, not the system's own packages.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python versions.py`
- macOS / Linux: `python3 versions.py`

Expected output:

```
package             installed  result
aiohttp             3.9.5      UPDATE: 3.10.11
jinja2              3.1.6      ok
pillow              9.5.0      UPDATE: 10.2.0
requests            2.31.0     UPDATE: 2.32.0
3 of 4 need an update
```

## Files

- `versions.py`
- `versions_v1.py`
- `packages.txt`
- `fixed_in.txt`
- `new_since.py`

## Challenge

2.0 and 2.0.0 are the same version. Make the script agree.

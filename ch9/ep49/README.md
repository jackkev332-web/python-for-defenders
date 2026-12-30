# Episode 49 — Can you get it back?

Python for Defenders · Chapter 9: Get it back (Beginner)

Video: coming soon

## Try it

- In this folder, run these one after the other: `python make_shop.py`, `python backup.py shop shop.zip`,
  `python damage.py`. The last one is practice only: it changes a price in `shop` and adds `shop/pay.html`.
- `python restore_v1.py` is the first try. `python show.py shop` shows what it left behind.
- Then run `restore.py` as below. It unzips into a new folder named after today's date, compares it with `shop`
  and writes `restore_test.html`. A second run on the same day needs another folder name:
  `python restore.py shop.zip shop NAME`.
- Exit code: 0 the folder is the same as the backup, 1 it differs, 2 the test did not run (wrong name, folder
  not empty, unreadable backup).
- Only restore zip files you made yourself: Python's documentation warns about untrusted archives.
- A backup made after a break-in holds the break-in too, so keep older copies. Only file names and contents are
  compared, not permissions or dates.
- `more_rows.py` answers episode 48's challenge (run `python make_copies.py` first).

## Run it

Open a terminal **in this folder**, then:

- Windows: `python restore.py shop.zip shop`
- macOS / Linux: `python3 restore.py shop.zip shop`

Expected output:

```
restore test: shop.zip into restored_2026-12-30
3 of 3 files came back
added   pay.html
exit code: 1
```

## Files

- `restore.py`
- `restore_page.py`
- `restore_v1.py`
- `show.py`
- `make_shop.py`
- `backup.py`
- `damage.py`
- `make_copies.py`
- `more_rows.py`

## Challenge

Run the restore test once a month, and get told when the exit code is not 0.

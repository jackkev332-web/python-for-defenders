# Episode 46 — Is your backup complete?

Python for Defenders · Chapter 9: Get it back (Beginner)

Video: coming soon

## Try it

- First run `python make_shop.py` to make the practice folder `shop`.
- `python backup_v1.py shop shop.zip` is the first try. `python inside.py shop.zip` shows what it really saved.
- `python backup.py FOLDER FILE.zip` saves every file under the folder and compares the zip with the disk.
  Exit code: 0 complete, 1 something is missing or different, 2 nothing to back up.
- Put the zip outside the folder you back up.
- The check uses the same search as the copy. Folders you may not read are skipped with no error, and links
  to folders are not followed, so both would miss them.
- Empty folders are left out. Nothing is encrypted.
- `watch.py` answers episode 45's challenge: put it next to that episode's files and run
  `python watch.py report.py projects`. A scheduled task needs that folder as its "Start in" folder.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python backup.py shop shop.zip`
- macOS / Linux: `python3 backup.py shop shop.zip`

Expected output:

```
backing up shop
3 of 3 files are in the backup
exit code: 0
```

## Files

- `backup.py`
- `backup_v1.py`
- `inside.py`
- `make_shop.py`
- `watch.py`

## Challenge

Put today's date in the backup's name, so a new one never replaces the last.

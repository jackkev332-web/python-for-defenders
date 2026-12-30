# Episode 48 — You copied the database. Is the data in it?

Python for Defenders · Chapter 9: Get it back (Beginner)

Video: coming soon

## Try it

- First run `python make_incidents.py`. It makes `incidents.db` with 1,000 made-up older incidents.
- In a second terminal in this folder, run `python incident_app.py`. It saves 500 more and keeps running.
- Back in the first terminal: `python copy_v1.py` is the first try, and
  `python count_rows.py backup.db incidents.db` shows what it left out. `python files.py incidents.db` shows the
  files. Then `python db_backup.py` (another database: `python db_backup.py NAME.db COPY.db`).
- Stop the app with Ctrl+C and try `copy_v1.py` again: now it is complete, which is why a plain copy looks fine
  when you test it on a quiet system.
- To start over, stop the app and delete `incidents.db` and `backup.db`.
- `db_backup.py` counts rows. It does not compare their values, and it is written for this database's table.
- `monthly.py` answers episode 47's challenge. It only prints which dates would stay.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python db_backup.py`
- macOS / Linux: `python3 db_backup.py`

Expected output:

```
backing up incidents.db
in the app: 1500  in the copy: 1500
exit code: 0
```

## Files

- `db_backup.py`
- `copy_v1.py`
- `make_incidents.py`
- `incident_app.py`
- `count_rows.py`
- `files.py`
- `monthly.py`

## Challenge

Date each copy, and keep an old one if it holds more rows than the new one.

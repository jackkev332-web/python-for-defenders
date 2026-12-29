# Episode 41 — One report page you can show

Python for Defenders · Chapter 7: Check your own server (Beginner)

Video: coming soon

## First: the data and the practice server

- `python make_case.py --strange` writes the practice day, with the one extra line.
- `python store.py cases/2026-11-09` puts it into `incidents.db` (episode 38).
- In a second terminal: `python practice_server.py` (episode 39; it opens doors on 127.0.0.1 only).

## Then try

- Run `python report.py 2026-11-09` and open `report.html` in your browser.
- `python report_v1.py 2026-11-09` is the first try: every table disappears. To get the tables back, run `report.py` again.
- Without `--strange` (delete `incidents.db` first) the first try looks fine. That is why this kind of mistake is easy to miss.

## Good to know

- `html.escape` is for text on the page. Don't put text from outside inside a script, a style or a link address.
- The report lists your open doors and your settings. Keep it private.
- Only check servers that are yours.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python report.py 2026-11-09`
- macOS / Linux: `python3 report.py 2026-11-09`

Expected output:

```
report.html written for 2026-11-09
```

## Files

- `report.py`
- `report_v1.py`
- `make_case.py`
- `practice_auth.log`
- `store.py`
- `watchdog.py`
- `doors.py`
- `settings.py`
- `sshd_config`
- `practice_server.py`

`practice_auth.log` is **synthetic**: every IP address is from the documentation ranges (192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24, RFC 5737).

## Challenge

Mark on the page what is new since yesterday. Share yours in the comments.

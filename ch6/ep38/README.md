# Episode 38 — Store incidents and compare days

Python for Defenders · Chapter 6: Keep the evidence (Intermediate)

Video: coming soon

## First: make the two cases and store them

- `python make_two_days.py` writes `cases/2026-11-09` and `cases/2026-11-10`: two days of **synthetic** logs.
- `python store.py cases/2026-11-09`, then `python store.py cases/2026-11-10`: puts both days in `incidents.db`.
- `python compare.py 2026-11-09 2026-11-10`: which addresses came back?

## Then try

- The first try is `store_v1.py`. Delete `incidents.db`, store both days with it, and compare again: a false row appears.
- `python -m sqlite3 incidents.db "SELECT ip, user FROM attempts WHERE fails = 1"` (Python 3.12 or newer) shows the strange name.
- It only touches your own practice database. Never try this against a system that isn't yours.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python compare.py 2026-11-09 2026-11-10`
- macOS / Linux: `python3 compare.py 2026-11-09 2026-11-10`

Expected output:

```
IP ADDRESS        11-09   11-10
203.0.113.45        212     187  came back
198.51.100.23         0      73  new
203.0.113.9          41      58  came back
198.51.100.77        96       0  gone
198.51.100.140       17       0  gone
```

## Files

- `compare.py`
- `store.py`
- `store_v1.py`
- `make_two_days.py`
- `make_server_logs.py`
- `watchdog.py`
- `practice_auth.log`
- `quiet_auth.log`
- `access.log`

`practice_auth.log` is **synthetic**: every IP address is from the documentation ranges (192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24, RFC 5737).

## Challenge

Compare a day you never stored. Everyone is "new". Make compare.py say that the day is missing. Share yours in the comments.

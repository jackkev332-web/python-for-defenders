# Episode 37 — Seal the evidence: prove your logs weren't changed

Python for Defenders · Chapter 6: Keep the evidence (Intermediate)

Video: coming soon

## First: make the practice logs and collect a case

- `python make_server_logs.py` writes `server_logs/`: one day of **synthetic** logs from two servers.
- `python collect.py server_logs cases/2026-11-09` copies them into a case folder (episode 36).

## Then try

- `python check.py cases/2026-11-09 YOUR_SEAL`: paste the line that `seal.py` printed
- `python change_log.py cases/2026-11-09/web01/auth.log`: plays the attacker on your own practice copy, then run the check again
- The first try is `seal_v1.py` and `check_v1.py` (save them as `seal.py` and `check.py` in another folder to run them)
- On Linux, `sha256sum -c fingerprints.txt` inside the case folder reads the same list

## Run it

Open a terminal **in this folder**, then:

- Windows: `python seal.py cases/2026-11-09`
- macOS / Linux: `python3 seal.py cases/2026-11-09`

Expected output:

```
3 fingerprints saved in fingerprints.txt
Your seal. Keep it somewhere else:
df21805bc90a82905670551e1a732ccc273d41e4e362c107dbd89339c2e365af
```

## Files

- `seal.py`
- `check.py`
- `seal_v1.py`
- `check_v1.py`
- `change_log.py`
- `collect.py`
- `list_case.py`
- `make_server_logs.py`
- `watchdog.py`
- `practice_auth.log`
- `quiet_auth.log`
- `access.log`

`practice_auth.log` is **synthetic**: every IP address is from the documentation ranges (192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24, RFC 5737).

## Challenge

Put a new log in a sealed case, then run check.py. It still says 3 of 3. Make it report files that aren't on the list. Share yours in the comments.

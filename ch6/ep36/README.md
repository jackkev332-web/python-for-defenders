# Episode 36 — Collect the evidence: copy every log safely

Python for Defenders · Chapter 6: Keep the evidence (Intermediate)

Video: coming soon

## First: make the practice logs

- `python make_server_logs.py` writes `server_logs/`: one day of **synthetic** logs from two servers (web01 was attacked, web02 was quiet).

## Also try

- `python collect_v1.py server_logs cases/first_try` then `python list_case.py cases/first_try`: the first try, which says 3 and keeps 2
- `python watchdog.py cases/2026-11-09/web01/auth.log`: the report, read from the copy
- Run `collect.py` a second time with the same case folder: it refuses

## Run it

Open a terminal **in this folder**, then:

- Windows: `python collect.py server_logs cases/2026-11-09`
- macOS / Linux: `python3 collect.py server_logs cases/2026-11-09`

Expected output:

```
saved cases/2026-11-09/web01/access.log
saved cases/2026-11-09/web01/auth.log
saved cases/2026-11-09/web02/auth.log
3 files copied, 3 files in the case
```

## Files

- `collect.py`
- `collect_v1.py`
- `list_case.py`
- `make_server_logs.py`
- `watchdog.py`
- `practice_auth.log`
- `quiet_auth.log`
- `access.log`

`practice_auth.log` is **synthetic**: every IP address is from the documentation ranges (192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24, RFC 5737).

## Challenge

Put a file called auth.log.1 in server_logs/web01. The script skips it. Make it collect that one too. Share yours in the comments.

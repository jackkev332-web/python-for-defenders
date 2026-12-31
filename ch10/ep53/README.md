# Episode 53 — What did your login just write down?

Python for Defenders · Chapter 10: A login that holds (Beginner)

Video: coming soon

## Try it

- This tests your own login inside one program: made-up users and passwords, no network.
- `python day.py login_v1` is the first try: the password typed into the name box lands in `login.log`.
- `python day.py login` is the fix: only known names are written, the rest as `(unknown name)`.
- `python watch.py` counts the failed logins in `login.log` and writes `report.html`.
- `python restart_demo.py` answers episode 52's challenge: used codes are kept in a file, `used.txt`, which
  this demo starts fresh each time.
- The secret in `codes.py` is the public test key from RFC 6238. Never use it for a real account.
- Limits: you no longer see which unknown names were tried, the log must still be protected, the used-codes
  file does not handle two logins at the same moment, and a real site should use a tested login library.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python day.py login`
- macOS / Linux: `python3 day.py login`

Expected output:

```
--- login.log ---
WARNING Failed login for (unknown name)
INFO Login for alice
WARNING Failed login for (unknown name)
WARNING Failed login for (unknown name)
WARNING Failed login for alice
WARNING Failed login for alice
WARNING Failed login for alice
WARNING Failed login for alice
WARNING Failed login for alice
WARNING Locked login for alice
```

## Files

- `day.py`
- `watch.py`
- `login.py`
- `login_v1.py`
- `users.py`
- `used_codes.py`
- `codes.py`
- `restart_demo.py`

## Challenge

Get told when an account reaches the lock.

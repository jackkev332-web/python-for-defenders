# Episode 51 — Can someone keep guessing forever?

Python for Defenders · Chapter 10: A login that holds (Beginner)

Video: coming soon

## Try it

- This tests your own login inside one program: one made-up user, no network.
- `python try_names.py login_v1` is the first try: the limit is 5, and 160 guesses are checked, because each
  spelling of the name gets its own count. It takes about a minute, since every check runs scrypt.
- `python try_names.py login` is the fix: the name is folded with `casefold()` before it is counted and checked.
- `python normal_day.py`: one typo, then the right password, and the count is cleared.
- `python raise_later.py` answers episode 50's challenge: each entry keeps the settings it was saved with.
- Limits: the count is in memory, a lock can keep the real user out, and one password tried once on many names
  is never locked. For a real site use a tested login library.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python try_names.py login`
- macOS / Linux: `python3 try_names.py login`

Expected output:

```
our own test, on our own login
spellings of alice: 32
guesses checked:    5
alice, right password: locked
```

## Files

- `try_names.py`
- `login.py`
- `login_v1.py`
- `users.py`
- `raise_later.py`
- `normal_day.py`

## Challenge

Let the lock end after 15 minutes.

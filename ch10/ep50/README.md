# Episode 50 — Where do you keep the passwords?

Python for Defenders · Chapter 10: A login that holds (Beginner)

Video: coming soon

## Try it

- `python users_v1.py` is the first try: two users with one password get one identical SHA-256 value.
- `python speed.py` measures how many guesses one processor core makes in a second. Your numbers will differ.
- `python try_settings.py` stops with `memory limit exceeded` on purpose: Python's default memory limit for
  scrypt is lower than what OWASP's settings need.
- `python make_users.py` saves a salt and a scrypt key per user in `users.json` (they are random, so yours
  differ). Then run `python try_login.py`.
- These are practice users. A real program asks for a password with `getpass.getpass()`, never as part of a
  command. For a real site use a tested login library. OWASP's first choice is Argon2id (an extra package);
  scrypt is what it names next.
- `tell_me.py` answers episode 49's challenge. Run `python make_shop.py`, `python backup.py shop shop.zip`,
  `python damage.py`, then `python tell_me.py`.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python make_users.py`
- macOS / Linux: `python3 make_users.py`

Expected output:

```
what goes into users.json:
alice  salt 078f2574...  key 6ff3abaf2ea2...
bob    salt 033bbcfb...  key 5cf3f24645fa...
same key for both: False
```

## Files

- `make_users.py`
- `users.py`
- `try_login.py`
- `users_v1.py`
- `speed.py`
- `try_settings.py`
- `tell_me.py`
- `restore.py`
- `restore_page.py`
- `make_shop.py`
- `backup.py`
- `damage.py`

## Challenge

Save N, R and P next to each key, so you can raise them later.

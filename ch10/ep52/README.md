# Episode 52 — Can one login code work twice?

Python for Defenders · Chapter 10: A login that holds (Beginner)

Video: coming soon

## Try it

- This tests your own code checker inside one program: one made-up user, no network, no phone.
- `python twice.py code_check_v1` is the first try: the same code gets in at second 2 and again at second 9.
- `python twice.py code_check` is the fix: the step that was used is remembered, so the second try is refused.
- `python check_rfc.py` compares our codes with the test values printed in RFC 6238.
- `python lock_demo.py` answers episode 51's challenge: the lock ends after 15 minutes.
- The secret in `codes.py` is the standard's public test key. Never use it for a real account.
- Limits: the used codes are in memory, this checker takes only the current step, and a one-time code does not
  stop a fake page. For a real site use a tested login library.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python twice.py code_check`
- macOS / Linux: `python3 twice.py code_check`

Expected output:

```
who      code    answer   second
alice    081804  welcome      2
someone  081804  refused      9
someone  081804  refused     35
alice    050471  welcome     40
```

## Files

- `twice.py`
- `code_check.py`
- `code_check_v1.py`
- `codes.py`
- `check_rfc.py`
- `users.py`
- `lock_ends.py`
- `lock_demo.py`

## Challenge

Remember used codes after a restart.

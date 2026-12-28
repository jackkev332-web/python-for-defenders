# Episode 39 — Which doors are open on your server?

Python for Defenders · Chapter 7: Check your own server (Beginner)

Video: coming soon

## First: start the practice server

- In a second terminal: `python practice_server.py`. It opens three doors on your own computer only (127.0.0.1): ssh, a database and a website. They are empty: they accept a visitor and hang up. Stop it with Ctrl+C.
- Then run `python doors.py` in the first terminal.

## Then try

- The first try is `doors_v1.py`: one line is different, and it says the opposite for every door.
- `python practice_server.py ssh website` leaves the database out. Now `doors.py` has no surprise.
- Put your own server's doors in `DOORS`, and run it on that server. A door that needs more than half a second to answer looks closed: raise the time limit.
- It looks from the inside, so it can't tell who else can reach a door. Only check computers that are yours.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python doors.py`
- macOS / Linux: `python3 doors.py`

Expected output:

```
5 doors on this computer
ssh        2222  open
telnet     2323  closed
mail       2525  closed
database   3306  OPEN, not on my list
website    8080  open
```

## Files

- `doors.py`
- `doors_v1.py`
- `practice_server.py`

## Challenge

Save today's open doors in a file. Next time, make doors.py say which ones are new. Share yours in the comments.

# Episode 47 — Your cleanup can delete your good backups

Python for Defenders · Chapter 9: Get it back (Beginner)

Video: coming soon

## Try it

- First run `python make_shop.py` to make the practice folder `shop`.
- `python job.py` backs up `shop` into `backups`, named with today's date. Dates given after the name act out
  several nights: `python job.py 2027-03-01 2027-03-02 2027-03-03`.
- `python job_v1.py ...` is the first try. `python move_orders.py` plays the mistake, and `python show.py`
  shows which backups still hold the orders. Delete `backups` and `old-data`, then run `make_shop.py` again,
  to start over.
- The fix keeps any old backup that holds a file the folder no longer has, and ends with exit code 1.
- A file you removed on purpose counts as gone too: move the old backups that hold it away yourself.
- It compares names only: an emptied or damaged file keeps its name and is not noticed.
- One file name per day: a second run on the same day replaces that day's backup.
- Oldest means the earliest date in the name. The practice dates are in 2027: a plain `python job.py` after
  them in the same folder makes a backup that sorts as the oldest and is removed at once, so delete `backups`
  first. A computer clock set back would do the same.
- `KEEP = 3` is small so you can watch it work. Pick a number that covers how long a mistake could go unseen.

## Run it

Open a terminal **in this folder**, then:

- Windows: `python job.py 2027-03-01 2027-03-02 2027-03-03`
- macOS / Linux: `python3 job.py 2027-03-01 2027-03-02 2027-03-03`

Expected output:

```
nightly backup of shop
2027-03-01: 3 of 3 files
2027-03-02: 3 of 3 files
2027-03-03: 3 of 3 files
exit code: 0
```

## Files

- `job.py`
- `job_v1.py`
- `show.py`
- `move_orders.py`
- `backup.py`
- `make_shop.py`

## Challenge

Also keep the first backup of every month, whatever the cleanup decides.

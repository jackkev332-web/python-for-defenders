# Episode 40 — Are password logins really off?

Python for Defenders · Chapter 7: Check your own server (Beginner)

Video: coming soon

## Then try

- `python settings_v1.py sshd_config` is the first try: one line is different, and it says "ok" twice.
- `python ask_sshd.py sshd_config` asks the real `sshd` program (it needs OpenSSH's server program, version 9.3 or newer for `-G`). It only reads the file and prints; it doesn't start a server. On an older server, `sudo sshd -T` prints the settings in use.
- `sshd_config_fixed` is the corrected practice file: `python settings.py sshd_config_fixed`.

## Your own server

- `python3 settings.py /etc/ssh/sshd_config` only reads the file. Only check servers that are yours.
- Before you turn off password logins, test that your key works, and keep one session open. Otherwise you can lock yourself out. A change counts only after the SSH service has reloaded its settings.
- It reads one file. Files that are pulled in with `Include` (Ubuntu does that at the very top) and `Match` rules are not checked, so "ok" is not a promise. `sudo sshd -T` includes those extra files.
- `KbdInteractiveAuthentication` can ask for a password too. Add it to `WANTED` with "no", and to `DEFAULTS` (small letters) with "yes".
- `prohibit-password` for root means: a key works, a password doesn't. The script still reports it, because `WANTED` says "no".

## Run it

Open a terminal **in this folder**, then:

- Windows: `python settings.py sshd_config`
- macOS / Linux: `python3 settings.py sshd_config`

Expected output:

```
settings in sshd_config
PermitRootLogin        yes  NOT what I want
PasswordAuthentication yes  NOT what I want
```

## Files

- `settings.py`
- `settings_v1.py`
- `ask_sshd.py`
- `sshd_config`
- `sshd_config_fixed`

## Challenge

Ubuntu reads the files in sshd_config.d first. Make settings.py read them too. Share yours in the comments.

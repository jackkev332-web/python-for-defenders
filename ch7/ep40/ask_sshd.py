# Ask sshd how IT reads a settings file - Python for Defenders, chapter 7 (episode 40)
# "sshd -G" only reads the file and prints the settings. It doesn't start a server.
import os
import shutil
import subprocess
import sys
from pathlib import Path

NAMES = ("permitrootlogin ", "passwordauthentication ")
PLACES = ("/usr/sbin", r"C:\Windows\System32\OpenSSH")


def ask(config):
    sshd = shutil.which("sshd", path=os.pathsep.join([os.environ["PATH"], *PLACES]))
    if not sshd:
        sys.exit("sshd is not installed here")
    r = subprocess.run([sshd, "-G", "-f", Path(config).resolve()], capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)
    return [line for line in r.stdout.splitlines() if line.startswith(NAMES)]


if __name__ == "__main__":
    print("sshd reads", sys.argv[1])
    print("\n".join(ask(sys.argv[1])))

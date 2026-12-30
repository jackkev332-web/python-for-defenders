"""Find every environment, check it, write the page."""
import sys

from check import installed
from find import environments
from look import look_up
from page import write


def check(packages):
    bad, missed = [], []
    for name, version in packages:
        try:
            note = look_up(name, version)
            if note:
                bad.append((name, version, note))
        except (OSError, ValueError):
            missed.append((name, version, "NOT CHECKED"))
    return bad, missed


def main(folder):
    envs = environments(folder)
    if not envs:
        print(f"no environments in {folder}")
        return 2
    sections, problems, unchecked = [], 0, 0
    for env in envs:
        packages = installed(env)
        bad, missed = check(packages)
        problems += len(bad)
        unchecked += len(missed)
        rows = bad + missed
        sections.append((env, len(packages), rows))
    status = f"{problems} with problems"
    status += f", {unchecked} not checked"
    if unchecked:
        colour, code = "warn", 2
    elif problems:
        colour, code = "bad", 1
    else:
        colour, code = "ok", 0
    write(status, colour, sections)
    print(status)
    print("exit code:", code)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))

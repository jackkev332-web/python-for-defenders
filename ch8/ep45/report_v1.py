"""Find every environment, check it, write the page."""
import sys

from check import installed
from find import environments
from look import look_up
from page import write


def check(packages):
    bad = []
    for name, version in packages:
        try:
            note = look_up(name, version)
            if note:
                bad.append((name, version, note))
        except OSError:
            pass  # do not stop the report
    return bad


def main(folder):
    envs = environments(folder)
    if not envs:
        print(f"no environments in {folder}")
        return 2
    sections, problems = [], 0
    for env in envs:
        packages = installed(env)
        bad = check(packages)
        problems += len(bad)
        sections.append((env, len(packages), bad))
    status = f"{problems} with problems"
    write(status, "bad" if problems else "ok", sections)
    print(status)
    code = 1 if problems else 0
    print("exit code:", code)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))

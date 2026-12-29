# Are password logins off? - Python for Defenders, chapter 7 (episode 40)
import sys

WANTED = {
    "PermitRootLogin": "no",
    "PasswordAuthentication": "no",
}
DEFAULTS = {
    "permitrootlogin": "prohibit-password",
    "passwordauthentication": "yes",
}


def read_settings(path):
    settings = {}
    with open(path, encoding="utf-8") as file:
        for line in file:
            words = line.split()
            if not words or words[0].startswith("#"):
                continue
            name = words[0].lower()
            if name == "match":
                break
            settings.setdefault(name, words[1])
    return DEFAULTS | settings


def main():
    settings = read_settings(sys.argv[1])
    wrong = 0
    print("settings in", sys.argv[1])
    for name, wanted in WANTED.items():
        value = settings[name.lower()]
        if value == wanted:
            note = "ok"
        else:
            note = "NOT what I want"
            wrong += 1
        print(f"{name:<22} {value:<4} {note}")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())

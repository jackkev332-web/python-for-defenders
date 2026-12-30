"""Episode 47's challenge: keep monthly backups."""

DAYS = ["2027-01-01", "2027-01-15", "2027-02-01",
        "2027-02-15", "2027-03-01", "2027-03-02",
        "2027-03-03", "2027-03-04"]


def to_keep(days, newest=3):
    days = sorted(days)
    first = {}
    for day in days:
        first.setdefault(day[:7], day)
    return set(days[-newest:]), set(first.values())


if __name__ == "__main__":
    recent, firsts = to_keep(DAYS)
    print("which backups stay?")
    for day in DAYS:
        if day in firsts:
            print(day, " keep: first of its month")
        elif day in recent:
            print(day, " keep: one of the newest 3")
        else:
            print(day, " delete")

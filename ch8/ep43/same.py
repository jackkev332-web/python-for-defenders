"""Last challenge: 2.0 and 2.0.0 are the same version."""


def numbers(version):
    parts = [int(part) for part in version.split(".")]
    while len(parts) > 1 and parts[-1] == 0:
        parts.pop()
    return tuple(parts)


print("is 2.0 the same as 2.0.0 ?")
print(numbers("2.0") == numbers("2.0.0"))

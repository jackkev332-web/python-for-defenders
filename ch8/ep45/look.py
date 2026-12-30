"""Episode 43's two questions about one package."""
from ask import ask, on_pypi, summary


def look_up(name, version):
    """What is wrong with this package, or None."""
    records = ask(name, version)
    if records:
        return summary(records)
    if on_pypi(name, version):
        return None
    return "NOT ON PyPI"

"""Last challenge: let Python print the list itself."""
from importlib.metadata import distributions

lines = []
for dist in distributions():
    lines.append(f"{dist.name}=={dist.version}")
print("# the packages of this Python")
print("\n".join(sorted(lines)))

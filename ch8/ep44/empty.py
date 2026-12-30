"""What do you get when there is no folder to search?"""
from importlib.metadata import distributions

print("searching no folders:")
print(list(distributions(path=[])))

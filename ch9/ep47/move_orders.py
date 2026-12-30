"""A practice mistake: moves the orders folder away."""
import shutil

shutil.move("shop/data", "old-data")
print("a practice mistake:")
print("shop/data was moved to old-data")

"""Run the restore test; speak up when it fails."""
import subprocess
import sys

print("monthly restore test")
test = [sys.executable, "restore.py", "shop.zip", "shop"]
done = subprocess.run(test, capture_output=True,
                      text=True)
if done.returncode == 0:
    print("restore test passed")
else:
    print("ALERT: the restore test did not pass")
    print(done.stdout.strip())
sys.exit(done.returncode)

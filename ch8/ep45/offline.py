"""Run one script with the internet cut off for it."""
import os
import runpy
import sys

# its web requests now go to a port where nothing answers
os.environ["HTTPS_PROXY"] = "http://127.0.0.1:9"
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")

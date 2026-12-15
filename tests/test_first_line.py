import subprocess
import sys


output = subprocess.check_output([sys.argv[1]])
if not output.startswith(b"Hello from CRAFTED PROJECT!\n"):
    raise AssertionError("Project1 first output line did not match expected greeting")

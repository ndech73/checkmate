import subprocess
import time

def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)

while True:
    git("add", "-A")                  # collect all changes
    git("commit", "-m", "Auto save")  # make a save point (if anything changed)
    result = git("push", "-u", "origin", "HEAD")  # send it to GitHub
    if result.returncode != 0:
        print(result.stderr)          # show what went wrong
    time.sleep(60)                    # wait 1 minute
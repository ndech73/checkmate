import subprocess
import time

def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)

print("Auto-push is running. Press Ctrl + C to stop.", flush=True)

while True:
    git("add", "-A")
    git("commit", "-m", "Auto save")
    result = git("push", "-u", "origin", "HEAD")
    now = time.strftime("%H:%M:%S")

    if result.returncode != 0:
        print(now, "❌ Push failed:", result.stderr, flush=True)
    elif "Everything up-to-date" not in result.stderr:
        print(now, "✅ Pushed to your repo!", flush=True)

    time.sleep(60)
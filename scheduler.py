#!/usr/bin/env python3
"""
scheduler.py — keeps running in the background and fires run_daily_brief.py
at 08:00 UTC every day.
"""
import os
import sys
import subprocess
import schedule
import time
from datetime import datetime
from pathlib import Path

WORK_DIR = Path(__file__).parent


def run_brief():
    print(f"[{datetime.utcnow().isoformat()}] Running daily brief...", flush=True)
    result = subprocess.run(
        [sys.executable, str(WORK_DIR / "run_daily_brief.py")],
        cwd=str(WORK_DIR),
    )
    if result.returncode == 0:
        print(f"[{datetime.utcnow().isoformat()}] Brief delivered successfully.", flush=True)
    else:
        print(f"[{datetime.utcnow().isoformat()}] Brief failed (exit {result.returncode}).", flush=True)


# Fire at 15:00 UTC every day (= 7:00 AM PST / UTC-8)
schedule.every().day.at("15:00").do(run_brief)

print(f"Guild scheduler running. Next brief at 15:00 UTC (7am PST) daily. (PID {os.getpid()})", flush=True)

while True:
    schedule.run_pending()
    time.sleep(30)

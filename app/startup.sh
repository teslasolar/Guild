#!/usr/bin/env bash
# startup.sh — run on container start to launch the daily brief scheduler

LOGFILE=/tmp/guild_brief.log
PIDFILE=/tmp/guild_scheduler.pid

# Kill any previous scheduler instance
if [ -f "$PIDFILE" ]; then
    OLD_PID=$(cat "$PIDFILE")
    kill "$OLD_PID" 2>/dev/null && echo "[startup] Stopped previous scheduler (PID $OLD_PID)"
    rm -f "$PIDFILE"
fi

echo "[startup] Starting Guild scheduler..."
nohup python /workspaces/Guild/scheduler.py >> "$LOGFILE" 2>&1 &
echo $! > "$PIDFILE"
echo "[startup] Scheduler started (PID $(cat $PIDFILE)). Logs: $LOGFILE"

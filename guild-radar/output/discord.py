"""Post brief to Discord via webhook. Free, no bot needed."""
import os
import requests
from config import OUTPUT


def post_to_discord(brief_text: str, ranked_topics: list = None):
    """Send the daily brief to a Discord channel via webhook."""
    webhook_url = os.environ.get("DISCORD_WEBHOOK_URL", "")
    if not webhook_url:
        print("No DISCORD_WEBHOOK_URL set, skipping Discord post")
        return

    # Discord max message length is 2000 chars — split if needed
    chunks = [brief_text[i:i + 1900] for i in range(0, len(brief_text), 1900)]

    for chunk in chunks:
        payload = {"content": f"```\n{chunk}\n```"}
        try:
            resp = requests.post(webhook_url, json=payload, timeout=10)
            if resp.status_code != 204:
                print(f"Discord webhook error: {resp.status_code}")
        except Exception as e:
            print(f"Discord error: {e}")

    # Send breakout alert if any topic scores above alert threshold
    if ranked_topics:
        for t in ranked_topics:
            if t["score"] >= OUTPUT["alert_threshold"]:
                alert = (
                    f"🚨 **BREAKOUT DETECTED** 🚨\n"
                    f"**{t['title']}** — Score: {t['score']}\n"
                    f"Peak ETA: ~{t.get('peak_eta_hours', '?')} hours\n"
                    f"**Create content NOW.**"
                )
                try:
                    requests.post(webhook_url, json={"content": alert}, timeout=10)
                except Exception as e:
                    print(f"Discord alert error: {e}")

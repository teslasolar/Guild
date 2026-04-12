"""Discord webhook output."""
import os
import requests
from datetime import datetime


def post_to_discord(brief, webhook_url=None):
    """Post brief to Discord webhook."""
    if not webhook_url:
        webhook_url = os.environ.get("DISCORD_WEBHOOK_URL", "")
    
    if not webhook_url:
        print("No Discord webhook URL set")
        return
    
    # Discord has 2000 char limit per message
    # Split brief into chunks
    lines = brief.split("\n")
    chunks = []
    current_chunk = ""
    
    for line in lines:
        if len(current_chunk + line + "\n") > 1900:  # leave room
            chunks.append(current_chunk)
            current_chunk = line + "\n"
        else:
            current_chunk += line + "\n"
    
    if current_chunk:
        chunks.append(current_chunk)
    
    # Post each chunk
    for chunk in chunks:
        payload = {"content": chunk}
        try:
            response = requests.post(webhook_url, json=payload)
            response.raise_for_status()
        except Exception as e:
            print(f"Discord post error: {e}")


def daily_post(topics):
    """Generate and post daily brief."""
    from output.brief import generate_brief
    
    brief = generate_brief(topics)
    post_to_discord(brief)
"""Generate daily brief markdown."""
from datetime import datetime
import os


def generate_brief(topics, date=None):
    """Generate a markdown brief from top topics."""
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")

    brief = f"# The Daily Brief — {date}\n*AI Craftspeople Guild Radar Edition*\n\n"
    brief += "🔮 **Top 10 Rising AI Topics** — Catch the wave before it peaks!\n\n"

    for i, topic in enumerate(topics[:10], 1):
        source = topic.get("source", "unknown")
        url = topic.get("url", "")
        title = topic.get("title", "")

        brief += f"**{i}. {title}**\n"
        brief += f"Source: {source}"
        if url:
            brief += f" | {url}"
        brief += "\n\n"

    return brief


def save_brief(brief, date=None):
    """Save brief to file."""
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")
    
    os.makedirs("output/briefs", exist_ok=True)
    filename = f"output/briefs/{date}.md"
    
    with open(filename, "w") as f:
        f.write(brief)
    
    return filename
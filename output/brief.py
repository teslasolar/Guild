"""Generate daily brief markdown."""
from datetime import datetime
import os


def generate_brief(topics, date=None):
    """Generate a markdown brief from top topics."""
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")
    
    brief = f"# The Daily Brief — {date}\n*AI Craftspeople Guild Radar Edition*\n\n"
    brief += "🔮 **Rising AI Topics** — Catch the wave before it peaks!\n\n"
    
    # Group by type
    by_type = {}
    for topic in topics[:10]:  # top 10
        ttype = topic.get("type", "general")
        if ttype not in by_type:
            by_type[ttype] = []
        by_type[ttype].append(topic)
    
    # Write sections
    for ttype, type_topics in by_type.items():
        brief += f"## {ttype.title()} Topics\n\n"
        for topic in type_topics:
            score = topic.get("score", 0)
            source = topic.get("source", "unknown")
            url = topic.get("url", "")
            title = topic.get("title", "")
            
            brief += f"- **{title}** (Score: {score}, Source: {source})\n"
            if url:
                brief += f"  - {url}\n"
            brief += "\n"
    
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
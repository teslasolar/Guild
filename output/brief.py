"""Generate daily brief markdown."""
from datetime import datetime
import os

TYPE_ICONS = {
    "fear":           "⚠️",
    "hype":           "🚀",
    "technical":      "🔬",
    "drama":          "🎭",
    "regulatory":     "⚖️",
    "product_launch": "✨",
    "general":        "💡",
}

SOURCE_ICONS = {
    "reddit":    "📡",
    "hackernews": "🔶",
    "arxiv":     "📄",
    "google":    "📈",
}


def _score_bar(score: float) -> str:
    """Convert a score (0–1 typical) to a compact visual bar."""
    filled = min(int(round(score * 5)), 5)
    return "█" * filled + "░" * (5 - filled)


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
        score = topic.get("score", 0.0)
        topic_type = topic.get("type", "general")

        type_icon = TYPE_ICONS.get(topic_type, "💡")
        source_icon = SOURCE_ICONS.get(source, "🔗")
        bar = _score_bar(score)

        brief += f"**{i}. {type_icon} {title}**\n"
        brief += f"{source_icon} {source} | Score: `{bar}` {score:.2f}"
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
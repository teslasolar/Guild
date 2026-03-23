"""Generate the daily brief as markdown."""
from datetime import datetime, timezone
from scoring.classifier import classify
from config import OUTPUT


CONTENT_SUGGESTIONS = {
    "fear": [
        "LinkedIn: Agree with the fear, pivot to guild rituals",
        "TikTok: 15-sec 'here's the fix' with Ritual reference",
        "YouTube: 'Why [topic] proves craft matters'",
    ],
    "hype": [
        "LinkedIn: 'We've been doing this. Here's the real review.'",
        "TikTok: 30-sec demo of your actual implementation",
        "YouTube: 'Honest review from production'",
    ],
    "technical": [
        "YouTube: Deep dive / benchmark / comparison",
        "GitHub: Update relevant guild repo",
        "LinkedIn: 'We built this. Here's what we learned.'",
    ],
    "product_launch": [
        "TikTok: 30-sec first look / reaction",
        "LinkedIn: 'We already use this in production. Here's our take.'",
        "YouTube: 'Honest Review — [Product]'",
    ],
    "drama": [
        "LinkedIn: Hot take with craft angle",
        "TikTok: 15-sec reaction",
    ],
    "regulatory": [
        "LinkedIn: 'Here's what this means for builders'",
        "YouTube: Explainer with guild perspective",
    ],
    "general": [
        "LinkedIn: Connect to guild's craft philosophy",
        "TikTok: Quick take",
    ],
}


def generate_brief(ranked_topics: list) -> str:
    """Generate markdown brief from ranked topics."""
    now = datetime.now(timezone.utc).strftime("%B %d, %Y")

    lines = [
        f"# THE RADAR — Guild Trend Brief",
        f"**{now}**",
        "",
        "---",
        "",
    ]

    hot = [t for t in ranked_topics if t["score"] >= OUTPUT["hot_threshold"]]
    warming = [t for t in ranked_topics if OUTPUT["warming_threshold"] <= t["score"] < OUTPUT["hot_threshold"]]
    cooling = [t for t in ranked_topics if t["score"] < OUTPUT["warming_threshold"]]

    # HOT
    lines.append("## HOT RIGHT NOW (create content TODAY)")
    lines.append("")
    if not hot:
        lines.append("*No hot topics detected. Check back later.*")
        lines.append("")
    for i, t in enumerate(hot[:OUTPUT["max_hot"]], 1):
        topic_type = classify(t["title"])
        suggestions = CONTENT_SUGGESTIONS.get(topic_type, CONTENT_SUGGESTIONS["general"])
        lines.append(f"### {i}. [SCORE: {t['score']}] \"{t['title']}\"")
        lines.append(f"- **Type**: {topic_type}")
        lines.append(f"- **Peak ETA**: ~{t.get('peak_eta_hours', '?')} hours")
        lines.append(f"- **Source**: {t['source']}")
        if t.get("url"):
            lines.append(f"- **Link**: {t['url']}")
        lines.append(f"- **Relevance to guild**: {t.get('relevance', 0)}/100")
        lines.append("- **Suggested content**:")
        for s in suggestions:
            lines.append(f"  - {s}")
        lines.append("")

    # WARMING
    lines.append("## WARMING UP (prep content, publish in 1-2 days)")
    lines.append("")
    for t in warming[:OUTPUT["max_warming"]]:
        topic_type = classify(t["title"])
        lines.append(f"- [SCORE: {t['score']}] \"{t['title']}\" ({topic_type}, {t['source']})")
    if not warming:
        lines.append("*No warming topics.*")
    lines.append("")

    # COOLING
    lines.append("## COOLING DOWN (skip unless unique angle)")
    lines.append("")
    for t in cooling[:OUTPUT["max_cooling"]]:
        lines.append(f"- [SCORE: {t['score']}] \"{t['title']}\" ({t['source']})")
    if not cooling:
        lines.append("*No cooling topics.*")
    lines.append("")

    return "\n".join(lines)

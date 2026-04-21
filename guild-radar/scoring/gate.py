"""R2 — The Gate. Noise filter. Most signals die here — and should."""
from config import GATE, AI_KEYWORDS, GUILD_EXPERTISE


def passes_gate(topic: dict) -> bool:
    """Return True if this topic should pass through to scoring."""
    # Must be fresh
    if topic.get("age_hours", 99) > GATE["max_age_hours"]:
        return False

    # Source-specific engagement floors
    source = topic.get("source", "")

    if source == "reddit":
        if topic.get("score_raw", 0) < GATE["reddit_min_upvotes"]:
            return False
        if topic.get("comments", 0) < GATE["reddit_min_comments"]:
            return False

    elif source == "hackernews":
        if topic.get("score_raw", 0) < GATE["hn_min_points"]:
            return False

    elif source == "arxiv":
        # arXiv passes by default in MVP (no cross-platform check yet)
        pass

    elif source == "google_trends":
        # Google Trends topics always pass — they're already filtered for rising
        pass

    # Must be AI-related (keyword check)
    title_lower = topic.get("title", "").lower()
    has_ai_keyword = any(kw in title_lower for kw in AI_KEYWORDS)
    has_guild_keyword = any(kw in title_lower for kw in GUILD_EXPERTISE)

    if not has_ai_keyword and not has_guild_keyword:
        # arXiv papers from AI feeds get a pass
        if source != "arxiv":
            return False

    return True


def filter_topics(topics: list) -> list:
    """Apply the gate to a list of topics. Returns those that pass."""
    passed = [t for t in topics if passes_gate(t)]
    killed = len(topics) - len(passed)
    print(f"R2 Gate: {len(passed)} passed, {killed} killed out of {len(topics)} total")
    return passed

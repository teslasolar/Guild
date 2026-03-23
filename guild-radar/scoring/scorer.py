"""Score and rank topics by content potential."""
from config import GUILD_EXPERTISE, WEIGHTS


def calculate_relevance(title: str) -> float:
    """How well does this topic match guild expertise? 0-100."""
    title_lower = title.lower()
    matches = sum(1 for kw in GUILD_EXPERTISE if kw in title_lower)
    return min(matches * 20, 100)


def calculate_velocity(topic: dict) -> float:
    """How fast is this rising? 0-100."""
    age = max(topic.get("age_hours", 12), 0.5)
    raw = topic.get("score_raw", 0)

    if topic["source"] == "google_trends":
        return 100 if topic.get("is_breakout") else min(raw / 100, 100)

    # For reddit/HN: points per hour, normalized
    velocity = raw / age
    return min(velocity * 2, 100)


def calculate_freshness(topic: dict) -> float:
    """How new is this? 0-100, decays over 48 hours."""
    age = topic.get("age_hours", 12)
    return max(0, 100 - (age / 48 * 100))


def estimate_peak(velocity: float, volume: float) -> int:
    """Rough estimate: hours until this topic peaks."""
    if velocity > 80:
        return 6
    elif velocity > 50:
        return 12
    elif velocity > 30:
        return 24
    else:
        return 48


def score_topic(topic: dict) -> dict:
    """Score a single topic. Returns enriched topic dict."""
    velocity = calculate_velocity(topic)
    freshness = calculate_freshness(topic)
    relevance = calculate_relevance(topic["title"])
    volume = min(topic.get("score_raw", 0) / 50, 100)
    competition = 50  # default — not measured yet

    score = (
        velocity   * WEIGHTS["velocity"] +
        freshness  * WEIGHTS["freshness"] +
        relevance  * WEIGHTS["relevance"] +
        volume     * WEIGHTS["volume"] +
        competition * WEIGHTS["competition"]
    )

    topic["score"] = round(score, 1)
    topic["velocity"] = round(velocity, 1)
    topic["freshness"] = round(freshness, 1)
    topic["relevance"] = round(relevance, 1)
    topic["volume"] = round(volume, 1)
    topic["peak_eta_hours"] = estimate_peak(velocity, volume)

    return topic


def rank_topics(topics: list) -> list:
    """Score all topics, deduplicate, sort by score descending."""
    scored = [score_topic(t) for t in topics]

    # Deduplicate by similar titles
    seen = set()
    unique = []
    for t in scored:
        key = t["title"].lower()[:50]
        if key not in seen:
            seen.add(key)
            unique.append(t)

    return sorted(unique, key=lambda x: x["score"], reverse=True)

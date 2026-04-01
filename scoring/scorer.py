"""Scoring engine for Guild Radar topics."""
from config import WEIGHTS, GUILD_EXPERTISE, TOPIC_TYPES, AI_KEYWORDS
import math
import re


def is_ai_relevant(topic):
    """Check if topic is AI-related based on keywords."""
    title_lower = topic["title"].lower()
    return any(keyword in title_lower for keyword in AI_KEYWORDS)


def score_topic(topic):
    """Score a single topic based on multiple factors."""
    title_lower = topic["title"].lower()

    # Velocity: normalize engagement/hour to avoid extreme outliers dominating ranking.
    velocity_raw = topic.get("engagement", 0) / max(topic.get("age_hours", 1), 0.1)
    velocity = min(math.log1p(max(velocity_raw, 0)) / math.log1p(500), 1)
    
    # Freshness: recency bonus (newer = higher score)
    freshness = max(0, 24 - topic.get("age_hours", 0)) / 24
    
    # Relevance: how well it matches guild expertise
    relevance_score = 0
    for expertise in GUILD_EXPERTISE:
        if expertise in title_lower:
            relevance_score += 1
    relevance = min(relevance_score / 3, 1)  # cap at 1
    
    # Volume: normalize raw source score with a log curve so sources are comparable.
    volume_raw = max(topic.get("score_raw", 0), 0)
    volume = min(math.log1p(volume_raw) / math.log1p(1000), 1)
    
    # Competition: if it's a breakout, lower competition score
    competition = 0.5 if topic.get("is_breakout", False) else 1
    
    source = topic.get("source", "")
    source_boost = {
        "reddit": 0.95,
        "hackernews": 1.05,
        "arxiv": 1.10,
        "google_trends": 1.05,
    }.get(source, 1.0)

    # Weighted score
    total_score = (
        velocity * WEIGHTS["velocity"] +
        freshness * WEIGHTS["freshness"] +
        relevance * WEIGHTS["relevance"] +
        volume * WEIGHTS["volume"] +
        competition * WEIGHTS["competition"]
    )

    return round(total_score * source_boost, 4)


def classify_topic(topic):
    """Classify topic type based on keywords."""
    title_lower = topic["title"].lower()
    
    for topic_type, keywords in TOPIC_TYPES.items():
        if any(kw in title_lower for kw in keywords):
            return topic_type
    
    return "general"


def deduplicate_topics(topics):
    """Remove duplicate topics based on title similarity."""
    seen = set()
    deduped = []
    
    for topic in topics:
        # Simple dedup: normalize title
        normalized = re.sub(r'[^\w\s]', '', topic["title"].lower())
        normalized = ' '.join(normalized.split()[:5])  # first 5 words
        
        if normalized not in seen:
            seen.add(normalized)
            deduped.append(topic)
    
    return deduped


def diversify_ranked_topics(topics):
    """Promote source diversity near the top while preserving score order within each source."""
    by_source = {}
    for topic in topics:
        source = topic.get("source", "unknown")
        by_source.setdefault(source, []).append(topic)

    # Ensure each source contributes at least one item if present.
    diversified = []
    source_order = sorted(
        by_source.keys(),
        key=lambda s: by_source[s][0]["score"] if by_source[s] else 0,
        reverse=True,
    )
    for source in source_order:
        if by_source[source]:
            diversified.append(by_source[source].pop(0))

    # Fill the rest by repeatedly taking the current strongest remaining head item.
    while True:
        available = [
            (items[0]["score"], source)
            for source, items in by_source.items()
            if items
        ]
        if not available:
            break
        _, best_source = max(available, key=lambda x: x[0])
        diversified.append(by_source[best_source].pop(0))

    return diversified


def rank_topics(topics):
    """Score, classify, dedup, and rank topics."""
    # Filter to AI-relevant topics only
    topics = [topic for topic in topics if is_ai_relevant(topic)]
    
    # Score each topic
    for topic in topics:
        topic["score"] = score_topic(topic)
        topic["type"] = classify_topic(topic)
    
    # Deduplicate
    topics = deduplicate_topics(topics)
    
    # Sort by score descending
    topics.sort(key=lambda x: x["score"], reverse=True)

    return diversify_ranked_topics(topics)
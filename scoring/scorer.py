"""Scoring engine for Guild Radar topics."""
from config import WEIGHTS, GUILD_EXPERTISE, TOPIC_TYPES, AI_KEYWORDS
import re


def is_ai_relevant(topic):
    """Check if topic is AI-related based on keywords."""
    title_lower = topic["title"].lower()
    return any(keyword in title_lower for keyword in AI_KEYWORDS)


def score_topic(topic):
    """Score a single topic based on multiple factors."""
    title_lower = topic["title"].lower()
    
    # Velocity: how fast it's rising (higher engagement per hour)
    velocity = topic.get("engagement", 0) / max(topic.get("age_hours", 1), 0.1)
    
    # Freshness: recency bonus (newer = higher score)
    freshness = max(0, 24 - topic.get("age_hours", 0)) / 24
    
    # Relevance: how well it matches guild expertise
    relevance_score = 0
    for expertise in GUILD_EXPERTISE:
        if expertise in title_lower:
            relevance_score += 1
    relevance = min(relevance_score / 3, 1)  # cap at 1
    
    # Volume: raw engagement score
    volume = min(topic.get("score_raw", 0) / 1000, 1)  # normalize
    
    # Competition: if it's a breakout, lower competition score
    competition = 0.5 if topic.get("is_breakout", False) else 1
    
    # Weighted score
    total_score = (
        velocity * WEIGHTS["velocity"] +
        freshness * WEIGHTS["freshness"] +
        relevance * WEIGHTS["relevance"] +
        volume * WEIGHTS["volume"] +
        competition * WEIGHTS["competition"]
    )
    
    return round(total_score, 2)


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
    
    return topics
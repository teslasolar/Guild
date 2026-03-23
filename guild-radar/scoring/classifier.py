"""Classify topics into types: fear, hype, technical, etc."""
from config import TOPIC_TYPES


def classify(title: str) -> str:
    """Return the topic type based on keyword matching."""
    title_lower = title.lower()

    scores = {}
    for topic_type, keywords in TOPIC_TYPES.items():
        matches = sum(1 for kw in keywords if kw in title_lower)
        if matches > 0:
            scores[topic_type] = matches

    if not scores:
        return "general"

    return max(scores, key=scores.get)

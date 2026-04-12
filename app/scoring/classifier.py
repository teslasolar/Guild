"""Classifier for topic types (placeholder for ML classifier)."""
from config import TOPIC_TYPES


def classify_topic_type(title):
    """Simple keyword-based classification."""
    title_lower = title.lower()
    
    for topic_type, keywords in TOPIC_TYPES.items():
        if any(kw in title_lower for kw in keywords):
            return topic_type
    
    return "general"
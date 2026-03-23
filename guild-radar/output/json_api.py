"""JSON output for dashboard consumption."""
import json
import os
from datetime import datetime, timezone


def save_json(ranked_topics: list, output_dir: str) -> str:
    """Save top ranked topics as JSON for dashboard consumption."""
    date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, f"{date_str}.json")

    # Include only serializable fields, top 20
    clean = []
    for t in ranked_topics[:20]:
        clean.append({
            "title": t.get("title", ""),
            "source": t.get("source", ""),
            "url": t.get("url", ""),
            "score": t.get("score", 0),
            "velocity": t.get("velocity", 0),
            "freshness": t.get("freshness", 0),
            "relevance": t.get("relevance", 0),
            "volume": t.get("volume", 0),
            "peak_eta_hours": t.get("peak_eta_hours", 48),
            "age_hours": t.get("age_hours", 0),
            "engagement": t.get("engagement", 0),
        })

    with open(path, "w") as f:
        json.dump(clean, f, indent=2)

    return path

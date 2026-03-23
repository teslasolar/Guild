"""
Guild Radar — Main entry point.
Run this on a schedule (GitHub Actions cron) or locally.

Architecture (The Radar rings):
  R0 — GROUND STATE: Data ingestion from all sources
  R1 — RAW SIGNAL: Feature extraction (keywords, velocity, sentiment)
  R2 — THE GATE: Noise filter (most signals die here)
  R3 — RESONANCE: Guild relevance mapping
  R4 — PATTERN ENGINE: Scoring + classification + content suggestions
  R5 — BOUNDARY LAYER: Output control (brief, alerts, suppression)
  R6 — OBSERVER: Meta-analysis (logged for weekly review)
"""
import os
import json
from datetime import datetime, timezone

from sources import google_trends, reddit, hackernews, arxiv
from scoring.gate import filter_topics
from scoring.scorer import rank_topics
from output.brief import generate_brief
from output.discord import post_to_discord
from output.json_api import save_json


def run():
    now = datetime.now(timezone.utc)
    print(f"[{now.isoformat()}] Radar scan starting...")

    # === R0: GROUND STATE — Ingest from all sources ===
    all_topics = []

    print("R0: Scanning Google Trends...")
    gt = google_trends.scrape()
    all_topics.extend(gt)
    print(f"  Found {len(gt)} topics")

    print("R0: Scanning Reddit...")
    rd = reddit.scrape()
    all_topics.extend(rd)
    print(f"  Found {len(rd)} topics")

    print("R0: Scanning Hacker News...")
    hn = hackernews.scrape()
    all_topics.extend(hn)
    print(f"  Found {len(hn)} topics")

    print("R0: Scanning arXiv...")
    ax = arxiv.scrape()
    all_topics.extend(ax)
    print(f"  Found {len(ax)} topics")

    print(f"R0 total raw topics: {len(all_topics)}")

    # === R1: RAW SIGNAL — Feature extraction happens inside each source ===
    # (keywords, velocity, engagement already extracted by source scrapers)

    # === R2: THE GATE — Noise filter ===
    gated = filter_topics(all_topics)

    # === R3 + R4: RESONANCE + PATTERN ENGINE — Score, classify, rank ===
    ranked = rank_topics(gated)
    print(f"R4: After scoring + dedup: {len(ranked)} topics")

    # === R5: BOUNDARY LAYER — Generate outputs ===
    brief = generate_brief(ranked)
    print("\n" + brief)

    # Save brief to file
    brief_dir = os.path.join(os.path.dirname(__file__), "output", "briefs")
    os.makedirs(brief_dir, exist_ok=True)
    date_str = now.strftime("%Y-%m-%d")
    brief_path = os.path.join(brief_dir, f"{date_str}.md")
    with open(brief_path, "w") as f:
        f.write(brief)
    print(f"Brief saved to {brief_path}")

    # Save JSON for dashboard
    json_path = save_json(ranked, brief_dir)
    print(f"JSON saved to {json_path}")

    # Post to Discord
    post_to_discord(brief, ranked)

    # === R6: OBSERVER — Log scan metadata for weekly review ===
    meta = {
        "timestamp": now.isoformat(),
        "sources": {
            "google_trends": len(gt),
            "reddit": len(rd),
            "hackernews": len(hn),
            "arxiv": len(ax),
        },
        "raw_total": len(all_topics),
        "after_gate": len(gated),
        "after_scoring": len(ranked),
        "hot_count": sum(1 for t in ranked if t["score"] >= 60),
        "warming_count": sum(1 for t in ranked if 40 <= t["score"] < 60),
        "top_topic": ranked[0]["title"] if ranked else None,
        "top_score": ranked[0]["score"] if ranked else 0,
    }
    meta_path = os.path.join(brief_dir, f"{date_str}-meta.json")
    with open(meta_path, "w") as f:
        json.dump(meta, f, indent=2)
    print(f"R6 meta saved to {meta_path}")

    print("Radar scan complete.")
    return ranked


if __name__ == "__main__":
    run()

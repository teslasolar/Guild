#!/usr/bin/env python3
"""Generate today's brief from all sources and post to Discord."""
import os
from pathlib import Path
from pathlib import Path

# Load .env
env_file = Path(__file__).parent / ".env"
if env_file.exists():
    for line in env_file.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, _, val = line.partition("=")
            os.environ.setdefault(key.strip(), val.strip())

from sources import hackernews, arxiv, google_trends, reddit
from scoring.scorer import rank_topics
from output.brief import generate_brief, save_brief
from deliver_brief import post_to_discord
import subprocess

print("Scraping all sources...")
all_topics = reddit.scrape() + hackernews.scrape() + arxiv.scrape() + google_trends.scrape()
ranked = rank_topics(all_topics)

print(f"Top topics: {len(ranked)}")
brief = generate_brief(ranked)
path = save_brief(brief)
print(f"Brief saved: {path}")

webhook = os.environ.get("DISCORD_WEBHOOK_URL", "")
if webhook:
    post_to_discord(brief, webhook)
    print("Posted to Discord.")
else:
    print("No webhook set, skipping Discord post.")

# Rebuild and publish GitHub Pages site
try:
    import publish_pages
    publish_pages.build_site()
    subprocess.run(["git", "add", "docs/index.html", f"output/briefs/{Path(path).name}"], check=True)
    subprocess.run(["git", "commit", "-m", f"Daily brief {Path(path).stem}"], check=True)
    subprocess.run(["git", "push"], check=True)
    print("GitHub Pages updated.")
except Exception as e:
    print(f"Pages publish failed (non-fatal): {e}")

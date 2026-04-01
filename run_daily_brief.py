#!/usr/bin/env python3
"""Generate today's brief from all sources and post to Discord."""
import importlib
import os
import subprocess
import sys
from pathlib import Path

# Load .env
env_file = Path(__file__).parent / ".env"
if env_file.exists():
    for line in env_file.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, _, val = line.partition("=")
            os.environ.setdefault(key.strip(), val.strip())

from scoring.scorer import rank_topics
from output.brief import generate_brief, save_brief

SOURCE_MODULES = ["reddit", "hackernews", "arxiv", "google_trends"]


def scrape_source(module_name: str):
    """Import and scrape a source module without crashing the whole pipeline."""
    try:
        module = importlib.import_module(f"sources.{module_name}")
        scrape_fn = getattr(module, "scrape", None)
        if scrape_fn is None:
            print(f"[warn] sources.{module_name} has no scrape()")
            return []

        topics = scrape_fn() or []
        print(f"[ok] {module_name}: {len(topics)} topics")
        return topics
    except Exception as exc:
        print(f"[warn] {module_name} scrape failed: {exc}")
        return []

print("Scraping all sources...")
all_topics = []
for source_name in SOURCE_MODULES:
    all_topics.extend(scrape_source(source_name))

ranked = rank_topics(all_topics)

print(f"Top topics: {len(ranked)}")
if not ranked:
    print("ERROR: No ranked topics generated; aborting publish to avoid empty brief.")
    sys.exit(1)

brief = generate_brief(ranked)
path = save_brief(brief)
print(f"Brief saved: {path}")

webhook = os.environ.get("DISCORD_WEBHOOK_URL", "")
if webhook:
    try:
        from deliver_brief import post_to_discord

        post_to_discord(brief, webhook)
        print("Posted to Discord.")
    except Exception as exc:
        print(f"ERROR: Discord post failed: {exc}")
        sys.exit(1)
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

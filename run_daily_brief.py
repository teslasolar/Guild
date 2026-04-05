#!/usr/bin/env python3
"""
run_daily_brief.py — End-to-end daily brief pipeline.

Steps:
  1. Scrape all sources (Google Trends, Reddit, Hacker News, arXiv)
  2. Score and rank topics
  3. Generate brief markdown
  4. Save brief to output/briefs/YYYY-MM-DD.md
  5. Post brief to Discord (non-fatal: warns and continues on failure)
  6. Publish GitHub Pages via publish_pages.py
  7. Commit and push updated brief + docs
"""
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from sources import google_trends, reddit, hackernews, arxiv
from scoring.scorer import rank_topics
from output.brief import generate_brief, save_brief
from deliver_brief import post_to_discord
import publish_pages


def _post_to_discord_safe(brief: str, webhook_url: str) -> None:
    """Post brief to Discord; log a warning on failure but do not raise."""
    try:
        post_to_discord(brief, webhook_url)
        print("Posted to Discord.")
    except Exception as exc:
        print(f"WARN: Discord post failed (continuing): {exc}")


def main() -> None:
    date = datetime.now().strftime("%Y-%m-%d")
    print(f"🔮 Running daily brief for {date}...")

    # Step 1: Scrape all sources
    all_topics = []

    print("📊 Scraping Google Trends...")
    try:
        all_topics.extend(google_trends.scrape())
    except Exception as exc:
        print(f"WARN: Google Trends scrape failed: {exc}")

    print("📱 Scraping Reddit...")
    try:
        all_topics.extend(reddit.scrape())
    except Exception as exc:
        print(f"WARN: Reddit scrape failed: {exc}")

    print("📰 Scraping Hacker News...")
    try:
        all_topics.extend(hackernews.scrape())
    except Exception as exc:
        print(f"WARN: Hacker News scrape failed: {exc}")

    print("📚 Scraping arXiv...")
    try:
        all_topics.extend(arxiv.scrape())
    except Exception as exc:
        print(f"WARN: arXiv scrape failed: {exc}")

    print(f"📈 Collected {len(all_topics)} raw topics")

    # Step 2: Score and rank
    print("⚖️ Scoring and ranking...")
    ranked_topics = rank_topics(all_topics)

    if not ranked_topics:
        print("ERROR: No ranked topics found after scoring. Cannot generate brief.")
        sys.exit(1)

    print(f"🏆 Top topic: {ranked_topics[0]['title']}")

    # Step 3 & 4: Generate and save brief
    print("📝 Generating brief...")
    brief = generate_brief(ranked_topics, date=date)
    filename = save_brief(brief, date=date)
    print(f"Brief saved: {filename}")

    # Step 5: Post to Discord (non-fatal)
    webhook = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()
    if webhook:
        _post_to_discord_safe(brief, webhook)
    else:
        print("No webhook set, skipping Discord post.")

    # Step 6: Publish GitHub Pages
    print("🌐 Publishing GitHub Pages...")
    try:
        publish_pages.build_site()
    except Exception as exc:
        print(f"WARN: GitHub Pages publish failed: {exc}")

    # Step 7: Commit and push changes
    print("📦 Committing changes...")
    try:
        repo_root = Path(__file__).parent
        subprocess.run(
            ["git", "add", "output/briefs/", "docs/"],
            cwd=str(repo_root),
            check=True,
        )
        has_staged = subprocess.run(
            ["git", "diff", "--cached", "--quiet"],
            cwd=str(repo_root),
        ).returncode != 0
        if has_staged:
            subprocess.run(
                ["git", "commit", "-m", f"chore: daily brief {date}"],
                cwd=str(repo_root),
                check=True,
            )
            subprocess.run(
                ["git", "push"],
                cwd=str(repo_root),
                check=True,
            )
            print("Changes committed and pushed.")
        else:
            print("No changes to commit.")
    except subprocess.CalledProcessError as exc:
        print(f"WARN: Git commit/push failed: {exc}")

    print("✅ Daily brief complete.")


if __name__ == "__main__":
    main()
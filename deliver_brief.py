#!/usr/bin/env python3
"""
deliver_brief.py — Post the latest (or today's) brief to Discord.

Usage:
    python deliver_brief.py              # posts today's brief
    python deliver_brief.py 2026-03-27  # posts a specific date's brief
"""

import os
import sys
from datetime import datetime
from pathlib import Path

# Load .env if present (no external dependency needed)
env_file = Path(__file__).parent / ".env"
if env_file.exists():
    for line in env_file.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, _, val = line.partition("=")
            os.environ.setdefault(key.strip(), val.strip())

import requests


WEBHOOK_URL = os.environ.get("DISCORD_WEBHOOK_URL", "")
BRIEFS_DIR = Path(__file__).parent / "output" / "briefs"


def _suppress_embeds(text: str) -> str:
    """Wrap bare URLs in <> so Discord does not generate link previews."""
    import re
    return re.sub(r'(?<![<\(])(https?://\S+)(?![>\)])', r'<\1>', text)


def post_to_discord(text: str, webhook_url: str) -> None:
    """Split text into ≤1900-char chunks and post each to Discord."""
    text = _suppress_embeds(text)
    lines = text.splitlines(keepends=True)
    chunks, current = [], ""

    for line in lines:
        if len(current) + len(line) > 1900:
            chunks.append(current)
            current = line
        else:
            current += line

    if current:
        chunks.append(current)

    for i, chunk in enumerate(chunks, 1):
        # flags=4 suppresses link embeds at the API level as a belt-and-suspenders measure
        payload = {"content": chunk, "flags": 4}
        resp = requests.post(webhook_url, json=payload, timeout=10)
        resp.raise_for_status()
        print(f"  posted chunk {i}/{len(chunks)} ({len(chunk)} chars)")


def load_brief(date_str: str) -> str:
    brief_path = BRIEFS_DIR / f"{date_str}.md"
    if not brief_path.exists():
        raise FileNotFoundError(f"No brief found at {brief_path}")
    return brief_path.read_text()


def main():
    if not WEBHOOK_URL:
        print("ERROR: DISCORD_WEBHOOK_URL is not set. Check your .env file.")
        sys.exit(1)

    date_str = sys.argv[1] if len(sys.argv) > 1 else datetime.now().strftime("%Y-%m-%d")

    print(f"Loading brief for {date_str}...")
    try:
        brief = load_brief(date_str)
    except FileNotFoundError as e:
        print(f"ERROR: {e}")
        sys.exit(1)

    print(f"Posting to Discord ({len(brief)} chars)...")
    try:
        post_to_discord(brief, WEBHOOK_URL)
        print("Done — brief delivered to Discord.")
    except requests.HTTPError as e:
        print(f"ERROR posting to Discord: {e}\nResponse: {e.response.text}")
        sys.exit(1)


if __name__ == "__main__":
    main()

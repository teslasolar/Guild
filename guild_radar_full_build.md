# Guild Radar — Full Build Spec for Knight2

Everything needed to build the `guild-radar` repo. This is a standalone project — do NOT put it in guild-workspace. Create its own repo (either under `aicraftspeopleguild` org or `guild-infra`).

## Hosting

**GitHub Actions** on the `guild-radar` repo itself. Each repo gets 2,000 free minutes/month. A 1-min scrape every 30 min = ~1,440 min/month. Fits in free tier.

The Radar runs on GitHub's servers. No local machine needed. No Firebase needed. No Ignition needed. Just a scheduled GitHub Action that commits results to the repo and/or posts to Discord webhook.

---

## Directory Structure

```
guild-radar/
├── sources/
│   ├── google_trends.py
│   ├── reddit.py
│   ├── hackernews.py
│   └── arxiv.py
├── scoring/
│   ├── scorer.py
│   └── classifier.py
├── output/
│   ├── discord.py
│   ├── brief.py
│   └── briefs/           # daily briefs committed here as markdown
│       └── 2026-03-24.md
├── config.py
├── radar.py               # main entry point
├── requirements.txt
├── README.md
└── .github/
    └── workflows/
        └── radar.yml      # scheduled GitHub Action
```

---

## requirements.txt

```
pytrends==4.9.2
praw==7.7.1
requests==2.31.0
feedparser==6.0.11
```

---

## config.py

```python
"""
Guild Radar — Configuration
"""

# Keywords the guild can credibly speak to
GUILD_EXPERTISE = [
    "ai development", "ai craft", "llm", "large language model",
    "open source ai", "ai safety", "ai ethics", "ai tools",
    "vibe coding", "ai jobs", "ai education", "ai agents",
    "prompt engineering", "ai art", "ai video", "ai music",
    "local llm", "edge ai", "ai coding", "ai startup",
    "depth estimation", "3d ai", "gaussian splatting",
    "voice synthesis", "voice cloning", "text to speech",
    "react", "three.js", "webxr", "firebase", "python",
    "scada", "industrial ai", "iot ai",
    "ai regulation", "ai governance", "ai bias",
    "chatgpt", "claude", "gemini", "mistral", "llama",
    "anthropic", "openai", "google ai", "meta ai",
]

# Google Trends seed keywords
TRENDS_KEYWORDS = [
    "artificial intelligence", "ChatGPT", "AI tools",
    "vibe coding", "AI jobs", "AI safety", "local LLM",
    "AI agent", "AI coding", "AI startup", "open source AI",
    "AI art", "AI video", "Claude AI", "Gemini AI",
]

# Reddit subreddits to monitor
SUBREDDITS = [
    "artificial", "MachineLearning", "LocalLLaMA",
    "singularity", "ChatGPT", "StableDiffusion",
    "OpenAI", "ClaudeAI", "programming", "ExperiencedDevs",
]

# Hacker News API
HN_API_BASE = "https://hacker-news.firebaseio.com/v0"

# arXiv RSS feeds
ARXIV_FEEDS = [
    "http://export.arxiv.org/rss/cs.AI",
    "http://export.arxiv.org/rss/cs.CL",
    "http://export.arxiv.org/rss/cs.CV",
]

# AI keywords for filtering
AI_KEYWORDS = [
    "ai", "artificial intelligence", "machine learning", "deep learning",
    "llm", "large language model", "neural", "gpt", "chatgpt", "claude",
    "gemini", "mistral", "llama", "openai", "anthropic", "transformer",
    "diffusion", "generative", "prompt", "fine-tune", "rag", "agent",
    "embedding", "token", "inference", "gpu", "cuda", "training",
    "ai safety", "alignment", "rlhf", "coding assistant", "copilot",
    "vibe coding", "ai art", "stable diffusion", "midjourney",
    "voice clone", "text to speech", "depth estimation", "computer vision",
]

# Scoring weights
WEIGHTS = {
    "velocity": 0.30,
    "freshness": 0.25,
    "relevance": 0.20,
    "volume": 0.15,
    "competition": 0.10,
}

# Topic type classification
TOPIC_TYPES = {
    "fear": ["dangerous", "risk", "replace", "job loss", "threat", "ban", "regulate", "safety", "harm"],
    "hype": ["breakthrough", "revolutionary", "game changer", "amazing", "billion", "funding", "raise"],
    "technical": ["paper", "arxiv", "benchmark", "model", "architecture", "training", "open source"],
    "drama": ["fired", "lawsuit", "controversy", "leaked", "scandal", "quit", "board"],
    "regulatory": ["eu", "act", "regulation", "congress", "senate", "bill", "compliance"],
    "product_launch": ["launch", "release", "announce", "new feature", "update", "available", "beta"],
}
```

---

## sources/google_trends.py

```python
"""Google Trends — finds rising search queries. No API key needed."""
import time
from pytrends.request import TrendReq
from config import TRENDS_KEYWORDS


def scrape():
    pytrends = TrendReq(hl="en-US", tz=360)
    topics = []

    for i in range(0, len(TRENDS_KEYWORDS), 5):
        batch = TRENDS_KEYWORDS[i:i + 5]
        try:
            pytrends.build_payload(batch, timeframe="now 7-d")
            related = pytrends.related_queries()

            for kw in batch:
                if kw not in related:
                    continue
                rising = related[kw].get("rising")
                if rising is not None and not rising.empty:
                    for _, row in rising.iterrows():
                        query = row.get("query", "")
                        value = row.get("value", 0)
                        topics.append({
                            "source": "google_trends",
                            "title": query,
                            "url": f"https://trends.google.com/trends/explore?q={query.replace(' ', '+')}",
                            "score_raw": min(value, 10000),
                            "is_breakout": value >= 5000,
                            "age_hours": 0,  # trends doesn't give exact time
                            "engagement": value,
                        })
            time.sleep(2)
        except Exception as e:
            print(f"Google Trends error: {e}")
            time.sleep(5)

    return topics
```

---

## sources/reddit.py

```python
"""Reddit — finds rising AI posts. Needs free API key from reddit.com/prefs/apps"""
import os
import time
import praw
from config import SUBREDDITS, AI_KEYWORDS


def scrape():
    client_id = os.environ.get("REDDIT_CLIENT_ID", "")
    client_secret = os.environ.get("REDDIT_CLIENT_SECRET", "")

    if not client_id or not client_secret:
        print("Reddit API keys not set, skipping")
        return []

    reddit = praw.Reddit(
        client_id=client_id,
        client_secret=client_secret,
        user_agent="guild-radar/1.0",
    )

    topics = []
    for sub_name in SUBREDDITS:
        try:
            sub = reddit.subreddit(sub_name)
            for post in sub.hot(limit=25):
                # Filter: must be recent (< 24 hours) and have traction
                age_hours = (time.time() - post.created_utc) / 3600
                if age_hours > 24:
                    continue
                if post.score < 30:
                    continue

                # Check if AI-related (for general subs like programming)
                title_lower = post.title.lower()
                if sub_name in ["programming", "ExperiencedDevs"]:
                    if not any(kw in title_lower for kw in AI_KEYWORDS):
                        continue

                # Comment velocity = engagement signal
                comment_velocity = post.num_comments / max(age_hours, 0.5)

                topics.append({
                    "source": "reddit",
                    "title": post.title,
                    "url": f"https://reddit.com{post.permalink}",
                    "score_raw": post.score,
                    "age_hours": round(age_hours, 1),
                    "engagement": round(comment_velocity, 1),
                    "subreddit": sub_name,
                    "comments": post.num_comments,
                })
        except Exception as e:
            print(f"Reddit error for r/{sub_name}: {e}")

    return topics
```

---

## sources/hackernews.py

```python
"""Hacker News — finds rising AI stories. No API key needed."""
import time
import requests
from config import HN_API_BASE, AI_KEYWORDS


def scrape():
    topics = []

    try:
        # Get top + new stories
        for endpoint in ["topstories", "newstories"]:
            resp = requests.get(f"{HN_API_BASE}/{endpoint}.json", timeout=10)
            story_ids = resp.json()[:50]  # top 50

            for story_id in story_ids:
                try:
                    item = requests.get(f"{HN_API_BASE}/item/{story_id}.json", timeout=5).json()
                    if not item or item.get("type") != "story":
                        continue

                    title = item.get("title", "")
                    title_lower = title.lower()

                    # Filter for AI-related
                    if not any(kw in title_lower for kw in AI_KEYWORDS):
                        continue

                    score = item.get("score", 0)
                    comments = item.get("descendants", 0)
                    created = item.get("time", time.time())
                    age_hours = (time.time() - created) / 3600

                    # Skip old stories
                    if age_hours > 24:
                        continue

                    # Velocity: points per hour
                    velocity = score / max(age_hours, 0.5)

                    topics.append({
                        "source": "hackernews",
                        "title": title,
                        "url": item.get("url", f"https://news.ycombinator.com/item?id={story_id}"),
                        "score_raw": score,
                        "age_hours": round(age_hours, 1),
                        "engagement": round(velocity, 1),
                        "comments": comments,
                        "hn_id": story_id,
                    })
                except Exception:
                    continue

                time.sleep(0.1)  # rate limit

    except Exception as e:
        print(f"HN error: {e}")

    return topics
```

---

## sources/arxiv.py

```python
"""arXiv — finds new AI papers via RSS. No API key needed."""
import feedparser
from config import ARXIV_FEEDS


def scrape():
    topics = []

    for feed_url in ARXIV_FEEDS:
        try:
            feed = feedparser.parse(feed_url)
            for entry in feed.entries[:20]:
                title = entry.get("title", "").replace("\n", " ").strip()
                link = entry.get("link", "")
                summary = entry.get("summary", "")[:200]

                topics.append({
                    "source": "arxiv",
                    "title": title,
                    "url": link,
                    "score_raw": 10,  # arxiv has no upvotes — baseline score
                    "age_hours": 12,  # RSS doesn't give exact time, assume recent
                    "engagement": 0,  # will be cross-referenced with reddit/twitter
                    "summary": summary,
                })
        except Exception as e:
            print(f"arXiv error for {feed_url}: {e}")

    return topics
```

---

## scoring/scorer.py

```python
"""Score and rank topics by content potential."""
from config import GUILD_EXPERTISE, WEIGHTS


def calculate_relevance(title: str) -> float:
    """How well does this topic match guild expertise? 0-100."""
    title_lower = title.lower()
    matches = sum(1 for kw in GUILD_EXPERTISE if kw in title_lower)
    return min(matches * 20, 100)


def calculate_velocity(topic: dict) -> float:
    """How fast is this rising? 0-100."""
    age = max(topic.get("age_hours", 12), 0.5)
    raw = topic.get("score_raw", 0)

    if topic["source"] == "google_trends":
        # Breakout = 100, otherwise scale by growth %
        return 100 if topic.get("is_breakout") else min(raw / 100, 100)

    # For reddit/HN: points per hour, normalized
    velocity = raw / age
    return min(velocity * 2, 100)


def calculate_freshness(topic: dict) -> float:
    """How new is this? 0-100, decays over 48 hours."""
    age = topic.get("age_hours", 12)
    return max(0, 100 - (age / 48 * 100))


def score_topic(topic: dict) -> dict:
    """Score a single topic. Returns enriched topic dict."""
    velocity = calculate_velocity(topic)
    freshness = calculate_freshness(topic)
    relevance = calculate_relevance(topic["title"])
    volume = min(topic.get("score_raw", 0) / 50, 100)  # normalize
    competition = 50  # default — we don't measure this yet

    score = (
        velocity   * WEIGHTS["velocity"] +
        freshness  * WEIGHTS["freshness"] +
        relevance  * WEIGHTS["relevance"] +
        volume     * WEIGHTS["volume"] +
        competition * WEIGHTS["competition"]
    )

    topic["score"] = round(score, 1)
    topic["velocity"] = round(velocity, 1)
    topic["freshness"] = round(freshness, 1)
    topic["relevance"] = round(relevance, 1)
    topic["volume"] = round(volume, 1)
    topic["peak_eta_hours"] = estimate_peak(velocity, volume)

    return topic


def estimate_peak(velocity: float, volume: float) -> int:
    """Rough estimate: hours until this topic peaks."""
    if velocity > 80:
        return 6
    elif velocity > 50:
        return 12
    elif velocity > 30:
        return 24
    else:
        return 48


def rank_topics(topics: list) -> list:
    """Score all topics, deduplicate, sort by score descending."""
    scored = [score_topic(t) for t in topics]

    # Deduplicate by similar titles
    seen = set()
    unique = []
    for t in scored:
        key = t["title"].lower()[:50]
        if key not in seen:
            seen.add(key)
            unique.append(t)

    return sorted(unique, key=lambda x: x["score"], reverse=True)
```

---

## scoring/classifier.py

```python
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
```

---

## output/brief.py

```python
"""Generate the daily brief as markdown."""
from datetime import datetime
from scoring.classifier import classify


CONTENT_SUGGESTIONS = {
    "fear": [
        "LinkedIn: Agree with the fear, pivot to guild rituals",
        "TikTok: 15-sec 'here's the fix' with Ritual reference",
        "YouTube: 'Why [topic] proves craft matters'",
    ],
    "hype": [
        "LinkedIn: 'We've been doing this. Here's the real review.'",
        "TikTok: 30-sec demo of your actual implementation",
        "YouTube: 'Honest review from production'",
    ],
    "technical": [
        "YouTube: Deep dive / benchmark / comparison",
        "GitHub: Update relevant guild repo",
        "LinkedIn: 'We built this. Here's what we learned.'",
    ],
    "product_launch": [
        "TikTok: 30-sec first look / reaction",
        "LinkedIn: 'We already use this in production. Here's our take.'",
        "YouTube: 'Honest Review — [Product]'",
    ],
    "drama": [
        "LinkedIn: Hot take with craft angle",
        "TikTok: 15-sec reaction",
    ],
    "regulatory": [
        "LinkedIn: 'Here's what this means for builders'",
        "YouTube: Explainer with guild perspective",
    ],
    "general": [
        "LinkedIn: Connect to guild's craft philosophy",
        "TikTok: Quick take",
    ],
}


def generate_brief(ranked_topics: list) -> str:
    """Generate markdown brief from ranked topics."""
    now = datetime.utcnow().strftime("%B %d, %Y")

    lines = [
        f"# THE RADAR — Guild Trend Brief",
        f"**{now}**",
        "",
        "---",
        "",
    ]

    # Split into tiers
    hot = [t for t in ranked_topics if t["score"] >= 60]
    warming = [t for t in ranked_topics if 40 <= t["score"] < 60]
    cooling = [t for t in ranked_topics if t["score"] < 40]

    # HOT
    lines.append("## HOT RIGHT NOW (create content TODAY)")
    lines.append("")
    if not hot:
        lines.append("*No hot topics detected. Check back later.*")
        lines.append("")
    for i, t in enumerate(hot[:5], 1):
        topic_type = classify(t["title"])
        suggestions = CONTENT_SUGGESTIONS.get(topic_type, CONTENT_SUGGESTIONS["general"])
        lines.append(f"### {i}. [SCORE: {t['score']}] \"{t['title']}\"")
        lines.append(f"- **Type**: {topic_type}")
        lines.append(f"- **Peak ETA**: ~{t.get('peak_eta_hours', '?')} hours")
        lines.append(f"- **Source**: {t['source']}")
        if t.get("url"):
            lines.append(f"- **Link**: {t['url']}")
        lines.append(f"- **Relevance to guild**: {t.get('relevance', 0)}/100")
        lines.append("- **Suggested content**:")
        for s in suggestions:
            lines.append(f"  - {s}")
        lines.append("")

    # WARMING
    lines.append("## WARMING UP (prep content, publish in 1-2 days)")
    lines.append("")
    for t in warming[:5]:
        topic_type = classify(t["title"])
        lines.append(f"- [SCORE: {t['score']}] \"{t['title']}\" ({topic_type}, {t['source']})")
    lines.append("")

    # COOLING
    lines.append("## COOLING DOWN (skip unless unique angle)")
    lines.append("")
    for t in cooling[:3]:
        lines.append(f"- [SCORE: {t['score']}] \"{t['title']}\" ({t['source']})")
    lines.append("")

    return "\n".join(lines)
```

---

## output/discord.py

```python
"""Post brief to Discord via webhook. Free, no bot needed."""
import os
import requests


def post_to_discord(brief_text: str):
    """Send the daily brief to a Discord channel via webhook."""
    webhook_url = os.environ.get("DISCORD_WEBHOOK_URL", "")
    if not webhook_url:
        print("No DISCORD_WEBHOOK_URL set, skipping Discord post")
        return

    # Discord max message length is 2000 chars
    # Split if needed
    chunks = [brief_text[i:i+1900] for i in range(0, len(brief_text), 1900)]

    for chunk in chunks:
        payload = {"content": f"```\n{chunk}\n```"}
        try:
            resp = requests.post(webhook_url, json=payload, timeout=10)
            if resp.status_code != 204:
                print(f"Discord webhook error: {resp.status_code}")
        except Exception as e:
            print(f"Discord error: {e}")
```

---

## radar.py (main entry point)

```python
"""
Guild Radar — Main entry point.
Run this on a schedule (GitHub Actions cron) or locally.
"""
import os
import json
from datetime import datetime

from sources import google_trends, reddit, hackernews, arxiv
from scoring.scorer import rank_topics
from output.brief import generate_brief
from output.discord import post_to_discord


def run():
    print(f"[{datetime.utcnow().isoformat()}] Radar scan starting...")

    # Collect from all sources
    all_topics = []

    print("Scanning Google Trends...")
    all_topics.extend(google_trends.scrape())
    print(f"  Found {len(all_topics)} topics")

    print("Scanning Reddit...")
    reddit_topics = reddit.scrape()
    all_topics.extend(reddit_topics)
    print(f"  Found {len(reddit_topics)} topics")

    print("Scanning Hacker News...")
    hn_topics = hackernews.scrape()
    all_topics.extend(hn_topics)
    print(f"  Found {len(hn_topics)} topics")

    print("Scanning arXiv...")
    arxiv_topics = arxiv.scrape()
    all_topics.extend(arxiv_topics)
    print(f"  Found {len(arxiv_topics)} topics")

    print(f"Total raw topics: {len(all_topics)}")

    # Score and rank
    ranked = rank_topics(all_topics)
    print(f"After dedup + scoring: {len(ranked)} topics")

    # Generate brief
    brief = generate_brief(ranked)
    print("\n" + brief)

    # Save brief to file
    date_str = datetime.utcnow().strftime("%Y-%m-%d")
    brief_dir = os.path.join(os.path.dirname(__file__), "output", "briefs")
    os.makedirs(brief_dir, exist_ok=True)
    brief_path = os.path.join(brief_dir, f"{date_str}.md")
    with open(brief_path, "w") as f:
        f.write(brief)
    print(f"Brief saved to {brief_path}")

    # Save raw data as JSON
    data_path = os.path.join(brief_dir, f"{date_str}.json")
    with open(data_path, "w") as f:
        json.dump(ranked[:20], f, indent=2)  # top 20 only

    # Post to Discord
    post_to_discord(brief)

    print("Radar scan complete.")


if __name__ == "__main__":
    run()
```

---

## .github/workflows/radar.yml

```yaml
name: Guild Radar — Daily Scan
on:
  schedule:
    # Run every 6 hours (4x/day to stay within free tier comfortably)
    - cron: '0 7,13,19,1 * * *'
  workflow_dispatch:  # manual trigger

jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Run Radar
        env:
          REDDIT_CLIENT_ID: ${{ secrets.REDDIT_CLIENT_ID }}
          REDDIT_CLIENT_SECRET: ${{ secrets.REDDIT_CLIENT_SECRET }}
          DISCORD_WEBHOOK_URL: ${{ secrets.DISCORD_WEBHOOK_URL }}
        run: python radar.py

      - name: Commit daily brief
        run: |
          git config user.name "Guild Radar Bot"
          git config user.email "radar@aicraftsguild.dev"
          git add output/briefs/
          git diff --cached --quiet || git commit -m "radar: daily brief $(date -u +%Y-%m-%d)"
          git push
```

---

## Secrets to configure in GitHub repo settings

```
REDDIT_CLIENT_ID     — from reddit.com/prefs/apps (free)
REDDIT_CLIENT_SECRET — from reddit.com/prefs/apps (free)
DISCORD_WEBHOOK_URL  — from Discord channel settings → Integrations → Webhooks (free)
```

Everything else (Google Trends, Hacker News, arXiv) needs no API key.

---

## How to run locally for testing

```bash
cd guild-radar
pip install -r requirements.txt
python radar.py
```

Reddit will be skipped if env vars aren't set. Everything else runs without keys.

---

## Total cost: $0/month

- GitHub Actions: free (2,000 min/month, we use ~120 min at 4x/day)
- pytrends: free
- Reddit API: free
- HN API: free
- arXiv RSS: free
- Discord webhook: free

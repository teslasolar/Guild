"""Reddit — finds rising AI posts using public RSS (no API key needed)."""
import time
import requests
import feedparser
from config import SUBREDDITS, AI_KEYWORDS

HEADERS = {"User-Agent": "guild-radar/1.0 (public RSS reader)"}


def scrape():
    topics = []

    for sub_name in SUBREDDITS:
        url = f"https://www.reddit.com/r/{sub_name}/hot/.rss?limit=25"
        try:
            resp = requests.get(url, headers=HEADERS, timeout=10)
            if resp.status_code == 429:
                print(f"Reddit rate limit hit for r/{sub_name}, skipping")
                continue
            resp.raise_for_status()
            feed = feedparser.parse(resp.content)

            for entry in feed.entries:
                title = entry.get("title", "")
                link = entry.get("link", "")
                published = entry.get("published_parsed")

                if published:
                    age_hours = (time.time() - time.mktime(published)) / 3600
                else:
                    age_hours = 1

                if age_hours > 24:
                    continue

                # For general subs, require AI relevance
                title_lower = title.lower()
                if sub_name in ["programming", "ExperiencedDevs"]:
                    if not any(kw in title_lower for kw in AI_KEYWORDS):
                        continue

                # RSS doesn't give score/comments — use freshness as proxy
                freshness_score = max(0, 24 - age_hours) * 5

                topics.append({
                    "source": "reddit",
                    "title": title,
                    "url": link,
                    "score_raw": freshness_score,
                    "age_hours": round(age_hours, 1),
                    "engagement": round(freshness_score / max(age_hours, 0.5), 1),
                    "subreddit": sub_name,
                    "comments": 0,
                    "image_url": None,
                })
        except Exception as e:
            print(f"Reddit error for r/{sub_name}: {e}")

    print(f"Reddit returned {len(topics)} posts")
    return topics
"""Hacker News — finds rising AI stories. No API key needed."""
import time
import requests
from config import HN_API_BASE, AI_KEYWORDS


def scrape():
    topics = []

    try:
        for endpoint in ["topstories", "newstories"]:
            resp = requests.get(f"{HN_API_BASE}/{endpoint}.json", timeout=10)
            story_ids = resp.json()[:50]

            for story_id in story_ids:
                try:
                    item = requests.get(f"{HN_API_BASE}/item/{story_id}.json", timeout=5).json()
                    if not item or item.get("type") != "story":
                        continue

                    title = item.get("title", "")
                    title_lower = title.lower()

                    if not any(kw in title_lower for kw in AI_KEYWORDS):
                        continue

                    score = item.get("score", 0)
                    comments = item.get("descendants", 0)
                    created = item.get("time", time.time())
                    age_hours = (time.time() - created) / 3600

                    if age_hours > 24:
                        continue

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

                time.sleep(0.1)

    except Exception as e:
        print(f"HN error: {e}")

    return topics

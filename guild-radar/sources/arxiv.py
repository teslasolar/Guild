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
                    "score_raw": 10,
                    "age_hours": 12,
                    "engagement": 0,
                    "summary": summary,
                })
        except Exception as e:
            print(f"arXiv error for {feed_url}: {e}")

    return topics

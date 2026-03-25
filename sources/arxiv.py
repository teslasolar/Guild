"""arXiv — finds new AI papers. No API key needed."""
import feedparser
from config import ARXIV_FEEDS, AI_KEYWORDS
import time


def scrape():
    topics = []

    for feed_url in ARXIV_FEEDS:
        try:
            feed = feedparser.parse(feed_url)

            for entry in feed.entries[:20]:  # last 20 papers
                title = entry.title
                title_lower = title.lower()

                # Filter for AI keywords
                if not any(kw in title_lower for kw in AI_KEYWORDS):
                    continue

                # Get published time
                published = entry.get("published_parsed")
                if published:
                    published_time = time.mktime(published)
                    age_hours = (time.time() - published_time) / 3600
                else:
                    age_hours = 0

                # arXiv papers are "new" if recent
                if age_hours > 48:  # skip older than 2 days
                    continue

                # Extract abstract if available
                summary = entry.get("summary", "")
                summary_lower = summary.lower()

                # Score based on keyword matches
                keyword_matches = sum(1 for kw in AI_KEYWORDS if kw in title_lower or kw in summary_lower)
                score = min(keyword_matches * 10, 100)  # arbitrary scoring

                topics.append({
                    "source": "arxiv",
                    "title": title,
                    "url": entry.link,
                    "score_raw": score,
                    "age_hours": round(age_hours, 1),
                    "engagement": score,  # placeholder
                    "summary": summary[:200] + "..." if len(summary) > 200 else summary,
                })

        except Exception as e:
            print(f"arXiv error for {feed_url}: {e}")

    return topics
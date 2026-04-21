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
                            "age_hours": 0,
                            "engagement": value,
                        })
            time.sleep(2)
        except Exception as e:
            print(f"Google Trends error: {e}")
            time.sleep(5)

    return topics

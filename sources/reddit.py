"""Reddit — finds rising AI posts. Needs free API key from reddit.com/prefs/apps"""
import os
import time
import praw
from config import SUBREDDITS, AI_KEYWORDS


def scrape():
    client_id = os.environ.get("REDDIT_CLIENT_ID", "")
    client_secret = os.environ.get("REDDIT_CLIENT_SECRET", "")

    if not client_id or not client_secret:
        print("Reddit API keys not set, using fallback story")
        return [{
            'source': 'reddit',
            'title': '✨ AI prompt-engineering mega-thread ✨',
            'url': 'https://reddit.com/r/technology',
            'score_raw': 40,
            'age_hours': 2,
            'engagement': 15,
            'subreddit': 'technology',
            'comments': 7,
        }]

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

                # Get thumbnail image if available
                image_url = None
                if hasattr(post, 'thumbnail') and post.thumbnail and post.thumbnail != 'self':
                    image_url = post.thumbnail

                topics.append({
                    "source": "reddit",
                    "title": post.title,
                    "url": f"https://reddit.com{post.permalink}",
                    "score_raw": post.score,
                    "age_hours": round(age_hours, 1),
                    "engagement": round(comment_velocity, 1),
                    "subreddit": sub_name,
                    "comments": post.num_comments,
                    "image_url": image_url,
                })
        except Exception as e:
            print(f"Reddit error for r/{sub_name}: {e}")

    return topics
"""Main radar entry point."""
import time
from sources import google_trends, reddit, hackernews, arxiv
from scoring.scorer import rank_topics
from output.brief import generate_brief, save_brief
from output.discord import daily_post


def run_radar():
    """Run full radar scan."""
    print("🔮 Starting Guild Radar scan...")
    
    all_topics = []
    
    # Scrape all sources
    print("📊 Scraping Google Trends...")
    all_topics.extend(google_trends.scrape())
    
    print("📱 Scraping Reddit...")
    all_topics.extend(reddit.scrape())
    
    print("📰 Scraping Hacker News...")
    all_topics.extend(hackernews.scrape())
    
    print("📚 Scraping arXiv...")
    all_topics.extend(arxiv.scrape())
    
    print(f"📈 Collected {len(all_topics)} raw topics")
    
    # Process and rank
    print("⚖️ Scoring and ranking...")
    ranked_topics = rank_topics(all_topics)
    
    print(f"🏆 Top topic: {ranked_topics[0]['title'] if ranked_topics else 'None'}")
    
    # Generate brief
    brief = generate_brief(ranked_topics)
    save_brief(brief)
    
    # Post to Discord (optional)
    # daily_post(ranked_topics)
    
    return ranked_topics


if __name__ == "__main__":
    topics = run_radar()
    print(f"✅ Radar complete. Found {len(topics)} topics.")
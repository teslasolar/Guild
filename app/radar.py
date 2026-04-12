"""Main radar entry point."""
import time
from sources import google_trends, reddit, hackernews, arxiv
from scoring.scorer import rank_topics
from output.brief import generate_brief, save_brief
from output.discord import daily_post

from content.holographic_effects import HolographicEffectGenerator
import os
import re

STATIC_GIF_DIR = os.path.join(os.getcwd(), 'static', 'gifs')


def slugify(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    return text.strip('-')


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

    # Ensure static GIF destination exists
    os.makedirs(STATIC_GIF_DIR, exist_ok=True)

    # Generate holographic GIFs for top trends (first 20 for performance)
    generator = HolographicEffectGenerator()
    for i, topic in enumerate(ranked_topics[:20]):
        try:
            slug = slugify(topic.get('title', f'topic-{i}'))
            output_name = f"{slug}.gif"
            output_path = os.path.join(STATIC_GIF_DIR, output_name)

            # Only regenerate if not already created
            if not os.path.exists(output_path):
                # Try to use article image as base
                base_image_path = None
                if topic.get('image_url'):
                    try:
                        # Download and save the image temporarily
                        import requests
                        response = requests.get(topic['image_url'], timeout=10)
                        if response.status_code == 200:
                            temp_image_path = os.path.join(STATIC_GIF_DIR, f"temp_{slug}.jpg")
                            with open(temp_image_path, 'wb') as f:
                                f.write(response.content)
                            base_image_path = temp_image_path
                    except Exception as e:
                        print(f"Failed to download image for {topic.get('title')}: {e}")
                
                generator.create_animated_holographic_gif(topic, output_path, base_image_path)
                
                # Clean up temp image
                if base_image_path and os.path.exists(base_image_path):
                    os.remove(base_image_path)

            topic['holo_gif'] = f"/static/gifs/{output_name}"
        except Exception as e:
            print(f"❌ Holographic GIF generation failed for {topic.get('title')}: {e}")
            topic['holo_gif'] = None

    # Generate brief
    brief = generate_brief(ranked_topics)
    save_brief(brief)
    
    # Post to Discord (optional)
    # daily_post(ranked_topics)
    
    return ranked_topics


if __name__ == "__main__":
    topics = run_radar()
    print(f"✅ Radar complete. Found {len(topics)} topics.")
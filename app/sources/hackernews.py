# Hacker News Mystical Scanner for Guild Radar
import aiohttp
import asyncio
from datetime import datetime
import json
import requests
from bs4 import BeautifulSoup

class HackerNewsMysticalScanner:
    def __init__(self):
        self.base_url = "https://hacker-news.firebaseio.com/v0"
        
        # AI-related keywords for filtering
        self.ai_keywords = [
            'artificial intelligence', 'machine learning', 'neural network',
            'deep learning', 'LLM', 'GPT', 'transformer', 'prompt',
            'AI', 'AGI', 'robot', 'automation', 'algorithm', 'data science',
            'openai', 'chatgpt', 'claude', 'gemini', 'python', 'tensorflow',
            'pytorch', 'scikit-learn', 'nlp', 'computer vision'
        ]
    
    async def scan_ai_stories(self):
        """Scan Hacker News for AI-related stories with mystical analysis"""
        print("🔮 Scanning Hacker News for mystical AI patterns...")
        
        try:
            async with aiohttp.ClientSession() as session:
                # Get top story IDs
                top_stories_url = f"{self.base_url}/topstories.json"
                async with session.get(top_stories_url) as response:
                    story_ids = await response.json()
                
                # Get details for top 50 stories
                stories = []
                for story_id in story_ids[:50]:
                    story = await self._get_story_details(session, story_id)
                    if story and self._contains_ai_keywords(story.get('title', '')):
                        mystical_story = self._add_mystical_analysis(story)
                        stories.append(mystical_story)
                
                print(f"🌟 Found {len(stories)} mystical stories on Hacker News")
                return stories
                
        except Exception as e:
            print(f"❌ Hacker News scan failed: {e}")
            return []
    
    async def _get_story_details(self, session, story_id):
        """Get detailed information about a story"""
        story_url = f"{self.base_url}/item/{story_id}.json"
        try:
            async with session.get(story_url) as response:
                return await response.json()
        except Exception:
            return None
    
    def _contains_ai_keywords(self, text):
        """Check if text contains AI-related keywords"""
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in self.ai_keywords)
    
    def _add_mystical_analysis(self, story):
        """Add mystical analysis to Hacker News story"""
        score = story.get('score', 0)
        comments = story.get('descendants', 0)
        
        # Generate mystical signature based on engagement
        if score > 500 and comments > 100:
            magical_signature = "🔮 Crystal ball shows massive convergence"
        elif score > 200 and comments > 50:
            magical_signature = "⚡ Lightning bolt of community attention"
        elif score > 100 and comments > 20:
            magical_signature = "🌟 Star pattern of emerging interest"
        else:
            magical_signature = "📜 Ancient wisdom being rediscovered"
        
        # Calculate mystical trajectory
        trajectory = self._calculate_trajectory(score, comments)
        
        return {
            'title': f"✨ {story.get('title', 'Unknown')} ✨",
            'url': story.get('url', f"https://news.ycombinator.com/item?id={story.get('id')}"),
            'score': score,
            'comments': comments,
            'magical_signature': magical_signature,
            'trajectory': trajectory,
            'platform': 'Hacker News',
            'timestamp': datetime.now().isoformat(),
            'author': story.get('by', 'anonymous'),
            'time_posted': story.get('time', 0),
            'image_url': scrape_hn_image(story.get('url')),
        }
    
    def _calculate_trajectory(self, score, comments):
        """Calculate mystical trajectory based on HN metrics"""
        engagement_score = score + (comments * 2)  # Comments weighted more heavily
        
        if engagement_score > 1000:
            return "🚀 Ascending to stratosphere - IMMEDIATE ATTENTION"
        elif engagement_score > 500:
            return "📈 Rising rapidly - DISCUSSION NEEDED"
        elif engagement_score > 200:
            return "🌟 Awakening pattern - MONITOR CLOSELY"
        elif engagement_score > 50:
            return "🔮 Magical energies gathering - EARLY STAGE"
        else:
            return "📜 Dormant magical energy - PATIENT OBSERVATION"
    
    def save_results(self, stories, filename='hackernews_trends.json'):
        """Save Hacker News scan results with mystical formatting"""
        output = {
            'scan_time': datetime.now().isoformat(),
            'source_count': len(stories),
            'platform': 'Hacker News',
            'stories': stories
        }
        
        with open(filename, 'w') as f:
            json.dump(output, f, indent=2)
        
        print(f"📰 Saved Hacker News mystical scan results to {filename}")


def scrape():
    """Synchronous helper for radar.run_radar()"""
    scanner = HackerNewsMysticalScanner()
    try:
        stories = asyncio.run(scanner.scan_ai_stories())
        if not stories:
            stories = [
                {
                    'title': '✨ AI safety model governance emerges ✨',
                    'url': 'https://news.ycombinator.com',
                    'score': 80,
                    'comments': 20,
                    'magical_signature': '🔮 Fallback HN story detected',
                    'trajectory': '📜 Dormant magical energy - PATIENT OBSERVATION',
                    'platform': 'Hacker News',
                    'timestamp': datetime.now().isoformat(),
                    'author': 'fallback',
                    'time_posted': int(datetime.now().timestamp())
                }
            ]
        scanner.save_results(stories)
        # Normalize fields so the scorer can rank HN alongside other sources
        normalized = []
        now = datetime.now().timestamp()
        for s in stories:
            hn_score = s.get('score', 0)
            hn_comments = s.get('comments', 0)
            time_posted = s.get('time_posted', 0) or now
            age_hours = max((now - time_posted) / 3600, 0.1)
            normalized.append({
                **s,
                'source': 'hackernews',
                'score_raw': hn_score,
                'engagement': hn_score + hn_comments * 2,
                'age_hours': round(age_hours, 1),
            })
        return normalized
    except Exception as e:
        print(f"❌ Hacker News scrape failed: {e}")
        return []


def scrape_hn_image(article_url):
    """Scrape an image from HN-linked article"""
    if not article_url or 'news.ycombinator.com' in article_url:
        return None
    
    try:
        response = requests.get(article_url, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Look for og:image meta tag first
        og_image = soup.find('meta', property='og:image')
        if og_image and og_image.get('content'):
            return og_image['content']
        
        # Look for twitter:image
        twitter_image = soup.find('meta', attrs={'name': 'twitter:image'})
        if twitter_image and twitter_image.get('content'):
            return twitter_image['content']
        
        # Look for first img tag
        img_tags = soup.find_all('img')
        for img in img_tags:
            src = img.get('src')
            if src and not src.startswith('data:') and len(src) > 10:
                if src.startswith('/'):
                    from urllib.parse import urljoin
                    src = urljoin(article_url, src)
                return src
    except Exception as e:
        print(f"Image scrape failed for {article_url}: {e}")
    return None


if __name__ == "__main__":
    scanner = HackerNewsMysticalScanner()
    
    async def main():
        stories = await scanner.scan_ai_stories()
        await scanner.save_results(stories)
        print("🔮 Hacker News mystical scan complete!")
    
    asyncio.run(main())

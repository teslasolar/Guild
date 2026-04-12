# Reddit Mystical Scanner for Guild Radar
import praw
import asyncio
from datetime import datetime, timedelta
import json

class RedditMysticalScanner:
    def __init__(self, client_id, client_secret, user_agent):
        self.reddit = praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            user_agent=user_agent
        )
        
        # AI-related subreddits to monitor
        self.subreddits = [
            'MachineLearning', 'singularity', 'artificial', 'LLM',
            'deeplearning', 'computervision', 'reinforcementlearning',
            'OpenAI', 'ChatGPT', 'MachineLearningNews', 'dataisbeautiful',
            'python', 'programming', 'tech', 'futurology'
        ]
        
        # Mystical keywords for pattern detection
        self.magical_keywords = [
            'crystal ball', 'prophecy', 'oracle', 'divination',
            'arcane', 'mystical', 'ancient wisdom', 'magical',
            'enchantment', 'spell', 'potion', 'wizard', 'sorcery'
        ]
    
    async def scan_ai_subreddits(self):
        """Scan AI-related subreddits for magical signals"""
        print("🔮 Scanning Reddit for mystical AI patterns...")
        
        magical_posts = []
        
        try:
            for subreddit_name in self.subreddits:
                try:
                    subreddit = self.reddit.subreddit(subreddit_name)
                    
                    # Get hot posts
                    for post in subreddit.hot(limit=10):
                        # Check if post contains magical or AI keywords
                        if self._contains_ai_keywords(post.title) or self._contains_ai_keywords(post.selftext):
                            
                            # Generate mystical signature
                            magical_signature = self._detect_magical_pattern(post.title + " " + post.selftext)
                            
                            post_data = {
                                'title': f"✨ {post.title} ✨",
                                'score': post.score,
                                'url': post.url,
                                'magical_signature': magical_signature,
                                'platform': 'Reddit',
                                'subreddit': subreddit_name,
                                'timestamp': datetime.fromtimestamp(post.created_utc).isoformat(),
                                'comments': post.num_comments,
                                'upvote_ratio': post.upvote_ratio,
                                'growth_potential': self._calculate_growth_potential(post)
                            }
                            
                            magical_posts.append(post_data)
                            
                except Exception as e:
                    print(f"❌ Error scanning r/{subreddit_name}: {e}")
                    continue
            
            print(f"🌟 Found {len(magical_posts)} mystical posts on Reddit")
            return magical_posts
            
        except Exception as e:
            print(f"❌ Reddit scan failed: {e}")
            return []
    
    def _contains_ai_keywords(self, text):
        """Detect AI-related keywords in text"""
        ai_keywords = [
            'artificial intelligence', 'machine learning', 'neural network',
            'deep learning', 'LLM', 'GPT', 'transformer', 'prompt',
            'AI', 'AGI', 'robot', 'automation', 'algorithm', 'data science'
        ]
        
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in ai_keywords)
    
    def _detect_magical_pattern(self, text):
        """Generate mystical signature based on content"""
        signatures = [
            "🔮 Crystal ball shows rising energy",
            "⚡ Lightning bolt of innovation detected", 
            "🌟 Star pattern alignment confirmed",
            "📜 Ancient scrolls mention similar patterns",
            "🦉 Owl wisdom validates this trend",
            "✨ Mystical convergence detected",
            "🌙 Time ripple in AI space",
            "🔥 Phoenix energy rising",
            "🌊 Wave of transformation detected"
        ]
        
        import random
        return random.choice(signatures)
    
    def _calculate_growth_potential(self, post):
        """Calculate growth potential based on Reddit metrics"""
        score = post.score
        comments = post.num_comments
        ratio = post.upvote_ratio
        
        # Growth potential calculation
        base_score = score * 0.3
        comment_score = comments * 0.2
        ratio_score = ratio * 100 * 0.5
        
        potential = base_score + comment_score + ratio_score
        
        if potential > 100:
            return "🚀 Explosive growth potential"
        elif potential > 50:
            return "📈 Strong upward trajectory"
        elif potential > 20:
            return "🌟 Moderate growth expected"
        else:
            return "🔮 Monitor for magical awakening"
    
    async def save_results(self, posts, filename='reddit_trends.json'):
        """Save Reddit scan results with mystical formatting"""
        output = {
            'scan_time': datetime.now().isoformat(),
            'source_count': len(posts),
            'subreddits_scanned': self.subreddits,
            'posts': posts
        }
        
        with open(filename, 'w') as f:
            json.dump(output, f, indent=2)
        
        print(f"📰 Saved Reddit mystical scan results to {filename}")

if __name__ == "__main__":
    # Example usage (you'll need to set up Reddit API credentials)
    scanner = RedditMysticalScanner(
        client_id="your_client_id",
        client_secret="your_client_secret",
        user_agent="GuildRadar/1.0"
    )
    
    async def main():
        posts = await scanner.scan_ai_subreddits()
        await scanner.save_results(posts)
        print("🔮 Reddit mystical scan complete!")
    
    asyncio.run(main())

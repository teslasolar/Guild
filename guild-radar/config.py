"""
Guild Radar — Configuration
"""

# Keywords the guild can credibly speak to
GUILD_EXPERTISE = [
    "ai development", "ai craft", "llm", "large language model",
    "open source ai", "ai safety", "ai ethics", "ai tools",
    "vibe coding", "ai jobs", "ai education", "ai agents",
    "prompt engineering", "ai art", "ai video", "ai music",
    "local llm", "edge ai", "ai coding", "ai startup",
    "depth estimation", "3d ai", "gaussian splatting",
    "voice synthesis", "voice cloning", "text to speech",
    "react", "three.js", "webxr", "firebase", "python",
    "scada", "industrial ai", "iot ai",
    "ai regulation", "ai governance", "ai bias",
    "chatgpt", "claude", "gemini", "mistral", "llama",
    "anthropic", "openai", "google ai", "meta ai",
]

# Google Trends seed keywords
TRENDS_KEYWORDS = [
    "artificial intelligence", "ChatGPT", "AI tools",
    "vibe coding", "AI jobs", "AI safety", "local LLM",
    "AI agent", "AI coding", "AI startup", "open source AI",
    "AI art", "AI video", "Claude AI", "Gemini AI",
]

# Reddit subreddits to monitor
SUBREDDITS = [
    "artificial", "MachineLearning", "LocalLLaMA",
    "singularity", "ChatGPT", "StableDiffusion",
    "OpenAI", "ClaudeAI", "programming", "ExperiencedDevs",
]

# Hacker News API
HN_API_BASE = "https://hacker-news.firebaseio.com/v0"

# arXiv RSS feeds
ARXIV_FEEDS = [
    "http://export.arxiv.org/rss/cs.AI",
    "http://export.arxiv.org/rss/cs.CL",
    "http://export.arxiv.org/rss/cs.CV",
]

# AI keywords for filtering
AI_KEYWORDS = [
    "ai", "artificial intelligence", "machine learning", "deep learning",
    "llm", "large language model", "neural", "gpt", "chatgpt", "claude",
    "gemini", "mistral", "llama", "openai", "anthropic", "transformer",
    "diffusion", "generative", "prompt", "fine-tune", "rag", "agent",
    "embedding", "token", "inference", "gpu", "cuda", "training",
    "ai safety", "alignment", "rlhf", "coding assistant", "copilot",
    "vibe coding", "ai art", "stable diffusion", "midjourney",
    "voice clone", "text to speech", "depth estimation", "computer vision",
]

# Scoring weights
WEIGHTS = {
    "velocity": 0.30,
    "freshness": 0.25,
    "relevance": 0.20,
    "volume": 0.15,
    "competition": 0.10,
}

# Topic type classification keywords
TOPIC_TYPES = {
    "fear": ["dangerous", "risk", "replace", "job loss", "threat", "ban", "regulate", "safety", "harm"],
    "hype": ["breakthrough", "revolutionary", "game changer", "amazing", "billion", "funding", "raise"],
    "technical": ["paper", "arxiv", "benchmark", "model", "architecture", "training", "open source"],
    "drama": ["fired", "lawsuit", "controversy", "leaked", "scandal", "quit", "board"],
    "regulatory": ["eu", "act", "regulation", "congress", "senate", "bill", "compliance"],
    "product_launch": ["launch", "release", "announce", "new feature", "update", "available", "beta"],
}

# Gate thresholds (R2)
GATE = {
    "max_age_hours": 48,
    "min_velocity": 5,
    "reddit_min_upvotes": 50,
    "reddit_min_comments": 10,
    "hn_min_points": 20,
    "arxiv_cross_platform_required": False,  # relaxed for MVP
    "youtube_min_views_6h": 10000,
    "producthunt_min_upvotes_6h": 100,
}

# Output thresholds (R5)
OUTPUT = {
    "hot_threshold": 60,
    "warming_threshold": 40,
    "alert_threshold": 85,
    "suppress_duplicate_hours": 4,
    "max_hot": 5,
    "max_warming": 5,
    "max_cooling": 3,
}

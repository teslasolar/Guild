# Guild Trend Engine — "The Radar"

## WHAT IT DOES

Scans Google Trends, Reddit, X/Twitter, Hacker News, and Product Hunt for AI-related topics that are **rising but haven't peaked**. Outputs a daily brief: "These topics are heating up. Here's the content to create today."

The goal is to post **before** the wave crests, not after. Being early is how small accounts get algorithmic boost — the platforms reward being first on a trending topic.

---

## ARCHITECTURE

```
┌─────────────────────────────────────────────────┐
│              GUILD TREND ENGINE                 │
│                 "The Radar"                     │
├─────────────────────────────────────────────────┤
│                                                 │
│  SOURCES (scraped every 30 min)                 │
│  ├── Google Trends API (pytrends)               │
│  ├── Reddit API (r/artificial, r/machinelearning│
│  │    r/LocalLLaMA, r/singularity, r/ChatGPT)   │
│  ├── X/Twitter API (ai, llm, openai hashtags)   │
│  ├── Hacker News API (front page + /new)        │
│  ├── Product Hunt API (ai category launches)    │
│  ├── YouTube Trending (tech category)           │
│  └── arXiv RSS (cs.AI, cs.CL, cs.CV)           │
│                                                 │
│  PROCESSING                                     │
│  ├── Extract keywords + entities                │
│  ├── Score: velocity (rising?) × volume × guild │
│  │          relevance (can we speak to this?)    │
│  ├── Deduplicate across sources                 │
│  ├── Classify: fear / hype / technical / drama  │
│  └── Rank by "catch window" (hours til peak)    │
│                                                 │
│  OUTPUT                                         │
│  ├── Discord bot: daily brief at 7am EST        │
│  ├── Slack webhook (if preferred)               │
│  ├── JSON API for dashboards                    │
│  └── Auto-draft content suggestions             │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## DATA SOURCES — FULL SPECS

### 1. Google Trends

```python
# pytrends — no API key needed
from pytrends.request import TrendReq

KEYWORDS = [
    "artificial intelligence", "AI tools", "ChatGPT", "Claude AI",
    "vibe coding", "AI jobs", "AI safety", "AI regulation",
    "AI art", "AI music", "AI video", "local LLM",
    "AI agent", "AI coding", "AI startup", "open source AI"
]

SCAN_INTERVAL = 30  # minutes
LOOKBACK = "now 7-d"  # 7-day window for velocity calc
GEOGRAPHY = ""  # worldwide

# Key metric: "rising" queries (>5000% growth = breakout)
# pytrends.related_queries() returns "rising" vs "top"
# We want RISING — these haven't peaked yet
```

### 2. Reddit

```python
# PRAW (Python Reddit API Wrapper) — free API key
SUBREDDITS = [
    "artificial",           # general AI
    "MachineLearning",      # technical ML
    "LocalLLaMA",           # open source / local AI
    "singularity",          # AI futurism / fear
    "ChatGPT",              # consumer AI
    "StableDiffusion",      # AI image gen
    "OpenAI",               # OpenAI ecosystem
    "ClaudeAI",             # Anthropic ecosystem
    "ExperiencedDevs",      # professional dev perspective
    "programming",          # general dev
]

# Score = upvotes × (comments / hours_since_post)
# High comment velocity on young posts = rising topic
# Filter: minimum 50 upvotes, less than 12 hours old
```

### 3. X / Twitter

```python
# X API v2 — Basic tier ($100/month) or scrape with nitter
TRACKED_HASHTAGS = [
    "#AI", "#ArtificialIntelligence", "#LLM", "#GPT",
    "#MachineLearning", "#AIArt", "#CodingWithAI",
    "#VibeCoding", "#OpenSourceAI", "#AITools",
    "#AIJobs", "#AISafety", "#TechTwitter"
]

TRACKED_ACCOUNTS = [
    # AI company accounts
    "OpenAI", "AnthropicAI", "GoogleAI", "MistralAI",
    # Influencer accounts that set agendas
    "kaborechicago", "emaborechicago", # etc
    # News accounts
    "TechCrunch", "TheVerge", "ArsTechnica"
]

# Metric: tweet volume per hour vs 7-day average
# Spike detection: >2x average = emerging topic
```

### 4. Hacker News

```python
# Free API — no key needed
# https://hacker-news.firebaseio.com/v0/

ENDPOINTS = {
    "top": "topstories.json",       # currently hot
    "new": "newstories.json",       # just posted
    "best": "beststories.json",     # all-time quality
}

# Key signal: new stories gaining points rapidly
# Score = points × (comments / age_hours)
# Filter: title contains AI-related keywords
# HN front page = already peaked. Watch /new for rising.
```

### 5. Product Hunt

```python
# GraphQL API — free key
# Watch for AI product launches getting early traction

# Signal: products in "Artificial Intelligence" category
# with >100 upvotes in first 6 hours
# These become content opportunities:
# "We reviewed [Product Hunt launch] — here's our take"
```

### 6. YouTube Trending

```python
# YouTube Data API v3 — free quota (10K units/day)
# Check trending videos in tech/science categories

# Signal: new videos about AI topics gaining views rapidly
# Opportunity: create response/reaction content
# "YouTube rewards content about trending topics"
```

### 7. arXiv Papers

```python
# RSS feed — free, no key
# http://export.arxiv.org/rss/cs.AI
# http://export.arxiv.org/rss/cs.CL  (computational linguistics)
# http://export.arxiv.org/rss/cs.CV  (computer vision)

# Signal: papers getting Twitter/Reddit buzz
# Cross-reference paper titles with Reddit/Twitter mentions
# "Explain this paper in 60 seconds" = reliable content format
```

---

## SCORING ALGORITHM

```python
def score_topic(topic):
    """
    Score a topic's content potential.
    Higher = more urgent to create content about.
    """

    # Velocity: how fast is it growing? (0-100)
    velocity = calculate_velocity(topic)
    # Volume: how many people are talking? (0-100)
    volume = normalize_volume(topic)
    # Guild relevance: can we credibly speak to this? (0-100)
    relevance = calculate_relevance(topic, GUILD_EXPERTISE)
    # Freshness: how new is this topic? (0-100, decays with time)
    freshness = 100 - (hours_since_first_mention / 48 * 100)
    # Competition: how many creators already covered this? (0-100, inverted)
    competition = 100 - count_existing_content(topic)

    # Weighted score
    score = (
        velocity   * 0.30 +  # rising fast = most important
        freshness  * 0.25 +  # being early matters
        relevance  * 0.20 +  # must be in our wheelhouse
        volume     * 0.15 +  # some audience must exist
        competition * 0.10   # less competition = easier win
    )

    # Classify the topic type
    topic_type = classify_topic(topic)
    # fear | hype | technical | drama | regulatory | product_launch

    # Estimate hours until peak
    peak_eta = estimate_peak_hours(velocity, volume)

    return {
        "topic": topic,
        "score": round(score, 1),
        "type": topic_type,
        "peak_eta_hours": peak_eta,
        "velocity": velocity,
        "volume": volume,
        "relevance": relevance,
        "freshness": freshness,
        "sources": get_sources(topic),  # which platforms detected it
        "suggested_content": generate_suggestions(topic, topic_type),
    }


GUILD_EXPERTISE = [
    "ai development", "ai craft", "llm", "open source ai",
    "ai safety", "ai ethics", "ai tools", "vibe coding",
    "ai jobs", "ai education", "3d ai", "depth estimation",
    "voice synthesis", "ai agents", "scada ai", "edge ai",
    "cost optimization", "prompt engineering", "ai art",
    "react", "three.js", "webxr", "firebase", "python",
]
```

---

## OUTPUT FORMAT — DAILY BRIEF

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  THE RADAR — Guild Trend Brief
  March 24, 2026 | 7:00 AM EST
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

HOT RIGHT NOW (create content TODAY):

1. [SCORE: 87] "Gemini 3 Pro generates images now"
   Type: product_launch
   Peak ETA: ~6 hours
   Sources: Reddit (r/ChatGPT, 2.4K upvotes), X (trending), HN (#3)
   Guild angle: "We already use Gemini 3 Pro for image gen.
                 Here's what it actually produces."
   Suggested content:
     - TikTok: 30-sec side-by-side of our the guild app images
     - LinkedIn: "We've been using this for 3 months. Here's the real review."
     - YouTube: "Gemini 3 Pro Image Generation — Honest Review from Production"

2. [SCORE: 74] "Vibe coding causes production outage at [Company]"
   Type: fear
   Peak ETA: ~12 hours
   Sources: HN (#8), Reddit (r/programming, 1.1K upvotes)
   Guild angle: "This is why Ritual 09 exists.
                 Falsify Before You Ship."
   Suggested content:
     - LinkedIn: "Vibe coding without craft is surgery without med school."
     - TikTok: "This company vibe-coded their way into a P0. Here's the fix."

3. [SCORE: 61] "New depth estimation model beats Depth Anything v2"
   Type: technical
   Peak ETA: ~24 hours
   Sources: arXiv (cs.CV), Reddit (r/MachineLearning, 340 upvotes)
   Guild angle: "We literally built a depth-to-3D pipeline.
                 Let's benchmark the new model."
   Suggested content:
     - YouTube: "New Depth Model vs Depth Anything v2 — Real Benchmark"
     - GitHub: Update depth-service to support new model

WARMING UP (prep content, publish in 1-2 days):

4. [SCORE: 48] "Apple announces AI features for Vision Pro 2"
   5. [SCORE: 42] "EU AI Act enforcement begins for high-risk systems"

COOLING DOWN (already peaked, skip unless unique angle):

6. [SCORE: 31] "OpenAI raises another round"
   7. [SCORE: 25] "AI-generated music copyright ruling"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## IMPLEMENTATION PLAN

### Phase 1: MVP (1 week) — `guild-radar` repo

```
guild-radar/
├── sources/
│   ├── google_trends.py    # pytrends scraper
│   ├── reddit.py           # PRAW scraper
│   ├── hackernews.py       # HN API scraper
│   └── arxiv.py            # RSS parser
├── scoring/
│   ├── velocity.py         # growth rate calculation
│   ├── relevance.py        # keyword matching to guild expertise
│   └── classifier.py       # fear/hype/technical classification
├── output/
│   ├── discord_bot.py      # post daily brief to Discord
│   ├── json_api.py         # FastAPI endpoint for dashboard
│   └── templates.py        # content suggestion generator
├── config.py               # keywords, subreddits, thresholds
├── scheduler.py            # cron: scan every 30 min, brief at 7am
├── requirements.txt
├── Dockerfile
└── README.md
```

**API keys needed:**
- Reddit (free): https://www.reddit.com/prefs/apps/
- YouTube Data API (free): Google Cloud Console
- X/Twitter (optional, $100/month for v2 basic)
- Everything else: free, no key

**Hosting**: Firebase Cloud Functions (free tier) or your Ignition gateway

### Phase 2: Intelligence Layer (week 2-3)

```
ADD:
  - LLM-powered content suggestion drafts (use Mistral free tier)
  - Auto-generate LinkedIn post drafts from trending topics
  - Auto-generate TikTok script outlines
  - Cross-reference guild repo activity with trending topics
    ("we already built something relevant to this trend")
  - Historical tracking: which topics did we catch early? which did we miss?
```

### Phase 3: Auto-Pilot (week 4+)

```
ADD:
  - Auto-post daily brief to all guild member DMs
  - "Claim" system: guild member claims a topic → others skip it
  - Performance tracking: which radar picks led to best content?
  - Feedback loop: content performance data trains better scoring
  - Integration with content calendar: auto-slot radar picks into open slots
```

---

## COST

```
Phase 1 (MVP):
  - pytrends: free
  - Reddit API: free
  - HN API: free
  - arXiv RSS: free
  - YouTube Data API: free (10K daily quota)
  - Hosting: Firebase free tier
  - Total: $0/month

Phase 2 (Intelligence):
  - Mistral API: free tier
  - Total: $0/month

Phase 3 (with X/Twitter):
  - X API Basic: $100/month
  - Total: $100/month (optional — can skip X and still work)
```

---

## WHO BUILDS THIS

| Component | Owner | Est. Time |
|-----------|-------|-----------|
| Reddit + HN scrapers | Guild Member 16 (Backend) | 2 days |
| Google Trends + arXiv | Guild Member 07 (ML/Data) | 2 days |
| Scoring algorithm | Knight1 or Knight2 | 1 day |
| Discord bot output | Guild Member 19 (Community) | 1 day |
| Dashboard UI | Guild Member 06 (Frontend) | 2 days |
| Content suggestion templates | Guild Member 17 (Writer) | 1 day |
| Deployment + scheduling | Guild Member 08 (DevOps) | 1 day |

**Total build time: ~1 week with 3-4 people working in parallel.**

This becomes Sprint 1's secret weapon — the other repos are the content, but The Radar tells you WHEN to post WHAT.

# Daily Brief Automation System

## Overview

The Guild Daily Brief Automation System transforms trending topics, Discord conversations, and emerging AI stories into a newspaper-style daily publication. It automatically generates, stores, and delivers briefs to Discord every day.

## Architecture

```
Discord Conversations
        ↓
DiscordConversationExtractor → Story Extraction
        ↓
Radar Topics (Trends) → Story Generation
        ↓
Topics → Mangatrek Comparator → Crossover Analysis
        ↓
NewspaperBriefGenerator → Full Brief (Markdown + Text)
        ↓
DailyBriefPipeline → Save Files + Post to Discord
```

## Components

### 1. Discord Conversation Extractor (`discord_extractor.py`)

Extracts Discord conversations and scores them for newsworthiness.

**Key Features:**
- Parse conversation threads from Discord message data
- Score conversations by engagement, keywords, and recency
- Extract key topics from discussion threads
- Format conversations into article snippets

**Usage:**
```python
from output.discord_extractor import DiscordConversationExtractor

extractor = DiscordConversationExtractor()
messages = [...]  # Discord message data
extractor.parse_conversation_data(messages)
top_conversations = extractor.get_top_conversations(num=5)
```

### 2. Story Generator (`story_generator.py`)

Converts raw content into newspaper-style stories with headlines, bylines, and formatting.

**Key Features:**
- Generate newspaper headlines from content
- Create bylines with rotating roles
- Format stories in multiple styles (newspaper ASCII, markdown, HTML)
- Support multiple story types (feature, breakthrough, discovery, etc.)

**Usage:**
```python
from output.story_generator import StoryGenerator

gen = StoryGenerator()
story = gen.create_story(
    content="We shipped new holographic effects!",
    author="Knight1",
    story_type="breakthrough",
    tags=["ui", "performance"]
)

# Format for display
print(gen.format_story(story, "newspaper"))
```

### 3. Guild Ads System (`guild_ads.py`)

Rotates funny, Guild-themed ads throughout the brief. Deterministic daily (same date = same ads).

**Key Features:**
- 15+ pre-written funny ads (Wand'Al Polishing, Automated Owl Post, etc.)
- Custom ad support
- Deterministic daily rotation (reproducible)
- Multiple display formats (ASCII, HTML, Markdown)
- Classified ads section

**Usage:**
```python
from output.guild_ads import GuildAds

ads_system = GuildAds()

# Get today's ads (always same for same date)
daily_ads = ads_system.get_daily_ads(num_ads=2, date="2026-03-26")

# Format as page section
ad_page = ads_system.format_ad_page(daily_ads, style="newspaper")
```

### 4. Mangatrek Comparator (`mangatrek_comparator.py`)

Analyzes Guild topics and finds relevant crossovers with the Mangatrek project.

**Key Features:**
- Fetch Mangatrek README and extract keywords
- Compute relevance scores between Guild and Mangatrek topics
- Suggest cross-promotion angles
- Identify collaboration opportunities

**Usage:**
```python
from output.mangatrek_comparator import MangatrekComparator

comparator = MangatrekComparator()
crossovers = comparator.find_crossover_opportunities(
    guild_topics=[...],
    max_crossovers=3
)

for co in crossovers:
    print(f"{co['guild_topic']} → {co['crossover_angle']}")
```

### 5. Newspaper Brief Generator (`newspaper_brief.py`)

Orchestrates all components to create a complete, formatted newspaper brief.

**Key Features:**
- Professional newspaper masthead and layout
- Table of contents
- Multi-section layout (Guild News, Trends, Crossovers, Ads, Announcements)
- Output in multiple formats (ASCII art, Markdown)
- Save to files automatically

**Usage:**
```python
from output.newspaper_brief import NewspaperBriefGenerator

gen = NewspaperBriefGenerator()

# Generate complete brief
brief = gen.create_full_brief(
    stories=[...],
    topics=[...],
    crossovers=[...],
    daily_ads=[...],
    include_ads=True
)

# Save to file
gen.save_brief(brief, format_type="txt")
```

### 6. Daily Brief Pipeline (`daily_pipeline.py`)

Orchestrates the entire end-to-end pipeline with error handling and logging.

**Pipeline Steps:**
1. Extract Discord conversations
2. Fetch radar topics
3. Generate stories
4. Find Mangatrek crossovers
5. Generate newspaper brief
6. Save to files
7. Post to Discord

**Usage:**
```python
from output.daily_pipeline import DailyBriefPipeline

pipeline = DailyBriefPipeline()
result = pipeline.run_full_pipeline()

# Result includes:
# - status: success/error
# - files: {text: path, markdown: path}
# - discord_posted: bool
# - stats: {stories, topics, crossovers, ads}
# - log: execution log
```

## Configuration

Set these environment variables:

```bash
# Discord Bot (for future DM/read features)
DISCORD_BOT_TOKEN=your_bot_token

# Discord Webhook (for posting briefs)
DISCORD_WEBHOOK_URL=your_webhook_url

# GitHub API (for Mangatrek comparisons)
GITHUB_TOKEN=your_github_token

# Pipeline settings
BRIEF_NUM_STORIES=5
BRIEF_NUM_ADS=2
BRIEF_CROSSOVERS=true
```

## Running Manually

### Generate today's brief:
```bash
python -c "from output.daily_pipeline import DailyBriefPipeline; \
           pipeline = DailyBriefPipeline(); \
           result = pipeline.run_full_pipeline()"
```

### Test story generation:
```bash
python output/story_generator.py
```

### Test ads system:
```bash
python output/guild_ads.py
```

## Integrating Discord Conversations

Currently, the system accepts Discord message data in this format:

```json
{
  "messages": [
    {
      "author": "Knight1",
      "content": "We shipped new features!",
      "timestamp": "2026-03-26T10:30:00",
      "reactions": ["🎉", "🔥"],
      "thread_replies": 5
    }
  ]
}
```

### To integrate with Discord bot:

1. Create a Discord bot with `discord.py`
2. Add command to export recent messages to JSON:
   ```python
   @bot.command()
   async def export_brief_data(ctx):
       """Export conversation threads for brief generation"""
       messages = []
       # Fetch recent messages with threads
       # Convert to format and save to output/discord_conversations.json
   ```

3. Call the pipeline after export

## Adding Custom Ads

```python
from output.guild_ads import GuildAds

ads = GuildAds()

ads.add_custom_ad(
    name="My Awesome Service",
    tagline="The Ultimate Description",
    description="Full marketing copy here",
    category="custom",
    frequency="rare"  # or "common"
)
```

## File Output Structure

```
output/
  briefs/
    2026-03-25.txt          # Text version (ASCII art)
    2026-03-25.md           # Markdown version (for Discord)
    2026-03-26.txt
    2026-03-26.md
    ...
  discord_conversations.json  # Source data
  newspaper_brief.py          # Main generator
  daily_pipeline.py           # Orchestrator
  ...
```

## Future Enhancements

1. **Discord Bot Integration**
   - Automatically pull conversations from specific channels
   - Filter by date/reactions for top stories
   - Archive conversations for analysis

2. **Advanced Topic Analysis**
   - NLP-based headline generation
   - Automatic story categorization
   - Sentiment analysis for tone

3. **Multi-Platform Distribution**
   - LinkedIn posts (different tone/format)
   - Twitter threads (condensed version)
   - Substack email (premium format)

4. **Interactive Features**
   - Voting on stories ("🔥 this!")
   - Custom topic tracking
   - Member spotlight rotation

5. **Analytics**
   - Track reader engagement per section
   - Monitor trending topics over time
   - Measure Mangatrek crossover success

## Troubleshooting

### No Discord post?
- Check `DISCORD_WEBHOOK_URL` is set
- Verify webhook still exists in Discord server
- Check permission on webhook

### Topics are stale?
- Make sure `google_trends.json` is being updated by radar.py
- Check file timestamps

### Ads not rotating?
- Ads rotation is deterministic by date
- Same date will always produce same ads
- Reset by changing date in tests

### Mangatrek comparator errors?
- Ensure GitHub API is accessible
- Set `GITHUB_TOKEN` for higher rate limits
- Set `BRIEF_CROSSOVERS=false` to skip if not needed

## Examples

### Example 1: Generate brief with Discord conversations

```python
from output.daily_pipeline import DailyBriefPipeline
import json

pipeline = DailyBriefPipeline()

# Load Discord conversations
with open("output/discord_conversations.json") as f:
    data = json.load(f)
    
pipeline.extractor.parse_conversation_data(data["messages"])

# Run full pipeline
result = pipeline.run_full_pipeline()
print(f"Brief saved: {result['files']['markdown']}")
```

### Example 2: Create brief without Discord (just trends)

```python
from output.daily_pipeline import DailyBriefPipeline

# Config to skip Discord
config = {"discord_bot_token": ""}

pipeline = DailyBriefPipeline(config)
result = pipeline.run_full_pipeline()

# Step 1 will be skipped, uses only Radar topics
```

### Example 3: Manually create Monday brief with featured stories

```python
from output.newspaper_brief import NewspaperBriefGenerator
from output.story_generator import StoryGenerator

gen = NewspaperBriefGenerator()
sg = StoryGenerator()

# Manually create featured stories
featured_stories = [
    sg.create_story(
        "Guild Members Ship New LLM Integration",
        author="Founder1",
        story_type="breakthrough"
    ),
    sg.create_story(
        "Radar Detects 47 Emerging AI Projects This Week",
        author="Knight3",
        story_type="discovery"
    )
]

# Generate brief with featured stories plus ads
brief = gen.create_full_brief(
    stories=featured_stories,
    topics=[],  # No trending topics this time
    include_ads=True
)

print(brief)
```

## Next Steps

1. **Integrate Discord Bot**: Set up a Discord bot to automatically pull conversations
2. **Set GitHub Actions**: Configure daily scheduled runs
3. **Customize Ads**: Add your own funny ads to the rotation
4. **Test Mangatrek Integration**: Verify crossover detection works
5. **Deploy**: Use GitHub Actions or external scheduler for daily runs

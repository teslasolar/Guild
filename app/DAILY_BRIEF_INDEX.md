# 📰 Guild Daily Brief - Complete System Index

Your full automated newspaper-style daily brief system is ready to go!

## 🚀 Start Here

**New to the system?** Start with one of these:
- 🎯 **[DAILY_BRIEF_QUICKSTART.md](DAILY_BRIEF_QUICKSTART.md)** - 3-step setup (read this first!)
- 🤖 **[discord_setup_guide.md](discord_setup_guide.md)** - Get Discord webhook working
- 📖 **[DAILY_BRIEF_SYSTEM_COMPLETE.md](DAILY_BRIEF_SYSTEM_COMPLETE.md)** - Full overview of what was built

## 📚 Documentation

### Quick References
- **[DAILY_BRIEF_QUICKSTART.md](DAILY_BRIEF_QUICKSTART.md)** - 3-step setup guide
- **[discord_setup_guide.md](discord_setup_guide.md)** - Discord webhook & bot setup
- **[DAILY_BRIEF_SYSTEM_COMPLETE.md](DAILY_BRIEF_SYSTEM_COMPLETE.md)** - Complete system overview

### Technical Documentation  
- **[daily_brief_automation_guide.md](daily_brief_automation_guide.md)** - Full architecture and API reference
- **.github/workflows/daily-brief.yml** - GitHub Actions workflow configuration

## 🔧 Components (All Located in `/output/`)

### Core Pipeline
| Component | File | Purpose |
|-----------|------|---------|
| **Pipeline Orchestrator** | `daily_pipeline.py` | Main entry point that runs 7-step pipeline |
| **Newspaper Generator** | `newspaper_brief.py` | Formats complete newspaper with layout |
| **Story Generator** | `story_generator.py` | Creates headlines, bylines, story formatting |

### Data Sources
| Component | File | Purpose |
|-----------|------|---------|
| **Discord Extractor** | `discord_extractor.py` | Extracts & scores Discord conversations |
| **Mangatrek Comparator** | `mangatrek_comparator.py` | Finds crossover topics with Mangatrek |
| **Ads System** | `guild_ads.py` | 15+ rotating funny Guild-themed ads |

### Output
| Location | Purpose |
|----------|---------|
| `output/briefs/YYYY-MM-DD.md` | Markdown brief (Discord-formatted) |
| `output/briefs/YYYY-MM-DD.txt` | ASCII art newspaper-style brief |
| `.github/workflows/daily-brief.yml` | GitHub Actions daily automation |

## 🎯 Key Features

✅ **Professional Newspaper Layout**
- Masthead with Guild branding
- Table of contents
- Multiple story sections  
- Classified ads page
- Professional footer

✅ **Automated Story Generation**
- Extracts Discord conversations
- Generates headlines & bylines
- Multiple formatting (ASCII, Markdown, HTML)
- 7 story types (breakthrough, feature, discovery, etc.)

✅ **Funny Rotating Ads**
- 15 pre-written Guild-themed ads
- Deterministic rotation (same date = same ads)
- Easy to add custom ads
- Classified ads format

✅ **Mangatrek Integration**
- Automatic crossover detection
- Relevance scoring (0-100)
- Suggested collaboration angles
- Weekly crossover opportunities

✅ **Complete Automation**
- GitHub Actions workflow
- Daily scheduled runs (9:00 AM UTC)
- One-click manual trigger
- Permanent GitHub archive

✅ **Discord Delivery**
- Automatic webhook posting
- Multi-message chunking for long briefs
- Markdown formatting

## ⚡ Quick Start

### 1. Setup Webhook (5 min)
```bash
1. Guild Discord Server
   → Right-click channel
   → Edit → Integrations → Webhooks → New Webhook
   → Name: "Daily Brief Automaton"
   → Copy URL to clipboard
```

### 2. Add GitHub Secret (2 min)
```bash
GitHub Repo → Settings → Secrets
→ New repository secret
→ Name: DISCORD_WEBHOOK_URL
→ Value: [paste webhook URL]
→ Save
```

### 3. Test Run (2 min)
```bash
GitHub → Actions → "Daily Guild Brief Generation"
→ Run workflow
→ Wait 2-3 minutes
→ Check Discord for brief!
```

## 🧪 Local Testing

```bash
# Set environment variable
export DISCORD_WEBHOOK_URL="your_webhook_url"

# Run pipeline
python output/daily_pipeline.py

# See brief posted to Discord instantly!
```

## 📋 Pipeline Steps

When the system runs, it executes these 7 steps:

1. **Extract Discord Conversations** - Pull recent threading discussions
2. **Fetch Radar Topics** - Get trending AI topics  
3. **Generate Stories** - Convert conversations into headlines + bylines
4. **Find Crossovers** - Detect Mangatrek relevance opportunities
5. **Generate Brief** - Format into complete newspaper layout
6. **Save to Files** - Archive to GitHub (markdown + text versions)
7. **Post to Discord** - Send formatted brief to Discord webhook

Each step has error handling and comprehensive logging.

## 🎨 Customization

### Change Schedule
Edit `.github/workflows/daily-brief.yml`:
```yaml
- cron: '0 14 * * *'  # 2 PM UTC instead of 9 AM
```

### Adjust Story Count
```yaml
BRIEF_NUM_STORIES: 10  # More stories (was 5)
```

### Add Custom Ads
Edit `output/guild_ads.py`:
```python
ads.add_custom_ad(
    name="Your Ad Name",
    tagline="Cool tagline",
    description="Full description",
    frequency="common"
)
```

### Disable Mangatrek Integration
```yaml
BRIEF_CROSSOVERS: false
```

## 📊 Example Output

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                    🔮 THE DAILY BRIEF 🔮                                     ║
║              AI CRAFTSPEOPLE GUILD RADAR EDITION                            ║
║                   2026-03-26 | GUILD EDITION                               ║
╚══════════════════════════════════════════════════════════════════════════════╝

TABLE OF CONTENTS
⚔️  GUILD NEWS.................................. 5 stories
🔮 RADAR TRENDS................................. Emerging AI topics  
🤝 CROSSOVER OPPORTUNITIES ..................... Mangatrek connections
📢 GUILD ANNOUNCEMENTS .......................... Community updates
🛍️  MARKETPLACE .................................. Featured sponsors

⚔️  GUILD NEWS & BREAKTHROUGH DISCOVERIES
═════════════════════════════════════════════════════════════════════════════

GUILD SHIPS REVOLUTIONARY HOLOGRAPHIC EFFECTS FOR RADAR!
Knight1, Staff Reporter | 2026-03-26

Guild reveals breakthrough in UI visualization. New effects run at 60fps...

🔮 RADAR TRENDING TOPICS
1. Multimodal LLM Advances [████████████████ 89] Source: ArXiv
2. Efficient Model Quantization [████████████ 76] Source: HackerNews
3. Real-time Data Processing [██████████ 65] Source: Reddit

🤝 MANGATREK CROSSOVERS
Guild's "Trending Detection" could power manga discovery systems...

🛍️  CLASSIFIED ADVERTISEMENTS
┌──────────────────────────────────────────┐
│ Wand'Al Polishing                        │
│ Des Libdil Demorating                    │
│ Keep your code & wands polished!        │
└──────────────────────────────────────────┘

📢 GUILD ANNOUNCEMENTS
• Follow for updates on new builds
• Comment 🔥 on trending topics to upvote
• Join Discord for real-time discussions
```

## 🔗 External Integration

### Discord Bot (Optional - Phase 2)
For automatic message extraction:
```python
@bot.command()
async def export_brief_data(ctx):
    # Exports recent conversations for brief generation
    # Instructions in discord_setup_guide.md
```

### Multi-Platform (Phase 3+)
- LinkedIn posts (different tone)
- Twitter threads (condensed)
- Substack email (premium format)
- Slack posts (team channels)

## 🛠️ Architecture

```
Discord → Extractor → Story Generator → Brief Formatter → GitHub + Discord
Topics  → Comparator →      ↓         → News Section  ↓
                          Ads System  → Classifieds   └→ Archive
                                    ↓
                              Multi-format output
                              (Markdown/ASCII/HTML)
```

## 📈 Success Criteria

✅ First brief appears in Discord at 9 AM UTC
✅ Different stories appear each day
✅ Same date shows same ads (deterministic)
✅ GitHub archive grows daily
✅ Mangatrek comparisons show when relevant
✅ Custom ads rotate when added

## 🐛 Troubleshooting

**Brief not appearing?**
- Check GitHub Actions logs
- Verify webhook URL in secrets
- Ensure bot has channel permissions

**Topics are stale?**
- Verify `google_trends.json` updated recently
- Check `radar.py` ran successfully

**Ads not rotating?**
- Ads are deterministic by date
- Same date = same ads (by design)
- Different dates = different ads

More help in `discord_setup_guide.md`

## 📈 Metrics

After first week, you'll have:
- 7 daily briefs archived on GitHub
- 35+ stories generated
- 14 ads shown
- Pattern data on trending topics
- Historical record of Guild activity

## 🎓 Learning Resources

- **Code is well-commented** - Read source files for implementation details
- **Each module is standalone** - Component files can be imported independently
- **Full logging** - Pipeline provides detailed execution logs

## ✨ What Makes This Special

1. **Newspaper Design** - Professional newspaper layout (not just data)
2. **Funny Ads** - Community personality with rotating ads
3. **Deterministic** - Same date always produces same output (reproducible)
4. **Modular** - Easy to extend and customize
5. **Automated** - Runs daily without manual intervention
6. **Archived** - Permanent GitHub record of each day

## 🚀 Next Steps

1. Follow **[DAILY_BRIEF_QUICKSTART.md](DAILY_BRIEF_QUICKSTART.md)** for 3-step setup
2. Test locally with your webhook URL
3. Customize ads to match Guild personality
4. Trigger first GitHub Actions run
5. Watch your first automated brief appear in Discord!

---

**Questions?** Check the documentation files linked above or review the well-commented Python source code in `output/`.

**Ready?** Start with [DAILY_BRIEF_QUICKSTART.md](DAILY_BRIEF_QUICKSTART.md) → 3 steps → Brief in Discord! 🎉

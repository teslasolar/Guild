# Guild Daily Brief - Quick Start Guide

## What You're Getting

A fully automated system to generate a **newspaper-style daily brief** that:

✅ Turns Discord conversations into news articles
✅ Highlights trending AI topics from your Radar  
✅ Finds crossovers with Mangatrek project
✅ Includes funny rotating ads (Wand'Al Polishing, Automated Owl Post, etc.)
✅ Posts to Discord automatically every day
✅ Saves to GitHub as permanent archive

## 3-Step Quick Start

### Step 1: Discord Webhook (5 minutes)

1. Go to your Guild Discord server
2. Right-click channel → Edit → Integrations → Webhooks → New Webhook
3. Name it "Daily Brief Automaton"
4. Copy the webhook URL

Add to GitHub Repository Secrets:
- Go to repo → Settings → Secrets and variables → Actions
- Click "New repository secret"
- Name: `DISCORD_WEBHOOK_URL`
- Paste your webhook URL

### Step 2: Trigger Workflow (2 minutes)

1. Go to your repo on GitHub
2. Click "Actions" tab
3. Find "Daily Guild Brief Generation" workflow
4. Click "Run workflow"
5. Done! It will run and post to Discord

### Step 3: Customize (Optional - 10 minutes)

**Add Custom Ads:**
Edit `output/guild_ads.py` and add your own:

```python
ads.add_custom_ad(
    name="Your Service",
    tagline="Your tagline",
    description="Your description",
    frequency="common"
)
```

**Adjust Settings:**
In `.github/workflows/daily-brief.yml` change:
```yaml
BRIEF_NUM_STORIES: 5        # More/fewer stories
BRIEF_NUM_ADS: 2            # More/fewer ads  
BRIEF_CROSSOVERS: true      # Include Mangatrek crossovers?
```

---

## What Happens Each Day

1. **9:00 AM UTC** - Workflow triggers automatically
2. GitHub extracts Discord conversations & trending topics
3. System generates newspaper-style brief with:
   - Professional masthead  
   - 5 top Guild stories
   - Top trending AI topics
   - Mangatrek crossover opportunities
   - 2 funny rotating ads
   - Guild announcements
4. Brief **both saved** to GitHub (`output/briefs/YYYY-MM-DD.md`)
5. Brief **posted to Discord** as formatted messages

---

## File Structure

After first run, you'll have:

```
output/briefs/
  2026-03-26.md      ← Discord-formatted markdown
  2026-03-26.txt     ← Newspaper ASCII art version
  2026-03-27.md      ← Next day's brief
  ...
```

Each brief is a permanent record of what was trending that day!

---

## Manual Local Testing

Want to test before scheduling?

```bash
# Set your webhook as env variable
export DISCORD_WEBHOOK_URL="your_webhook_url_here"

# Run the pipeline
python output/daily_pipeline.py
```

You should see a message appear in Discord within 5 seconds!

---

## Components Included

| Component | File | Purpose |
|-----------|------|---------|
| **Discord Extractor** | `output/discord_extractor.py` | Pulls & scores conversations |
| **Story Generator** | `output/story_generator.py` | Creates headlines & articles |
| **Ads System** | `output/guild_ads.py` | Funny rotating advertisements |
| **Mangatrek Comparator** | `output/mangatrek_comparator.py` | Finds crossover opportunities |
| **Newspaper Brief** | `output/newspaper_brief.py` | Formats complete newspaper |
| **Pipeline Orchestrator** | `output/daily_pipeline.py` | Runs all steps & posts to Discord |

---

## Example Output

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                    🔮 THE DAILY BRIEF 🔮                                     ║
║            AI CRAFTSPEOPLE GUILD RADAR EDITION                              ║
║                   2026-03-26 | GUILD EDITION                               ║
╚══════════════════════════════════════════════════════════════════════════════╝

⚔️  GUILD NEWS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

GUILD SHIPS REVOLUTIONARY HOLOGRAPHIC EFFECTS FOR RADAR!
Knight1, Staff Reporter | 2026-03-26

Guild reveals breakthrough in UI visualization. New effects run at 60fps
with GPU acceleration. See detailed technical breakdown in GitHub repo...

🔮 RADAR TRENDING TOPICS
█████████████████████████░░░░░░░░░░░░░░░░░░░░░░░ 87
1. Multimodal LLM Advances
   Source: ArXiv

[... more topics ...]

🤝 MANGATREK CROSSOVERS
Guild's "Trending Detection" could apply to manga content discovery...

🛍️  MARKETPLACE
┌─────────────────────────────┐
│ Wand'Al Polishing          │
│ Des Libdil Demorating      │
│ Keep your code polished!   │
└─────────────────────────────┘
```

---

## Customization Ideas

**1. Change Brief Schedule:**
In `.github/workflows/daily-brief.yml`, change this line:
```yaml
- cron: '0 9 * * *'  # Currently 9 AM UTC
```
To:
```yaml
- cron: '0 14 * * *'  # 2 PM UTC instead
```

**2. Add More Stories:**
Edit pipeline config:
```yaml
BRIEF_NUM_STORIES: 10  # Was 5
```

**3. Include Graphics:**
Update `process_images_in_brief()` function in `newspaper_brief.py` to add the radar-reference.png header!

**4. Multiple Channels:**
Create multiple webhooks and post different versions to different Discord channels

**5. Weekly Roundup:**
Modify cron to `0 9 * * 1` for Monday-only briefs

---

## Troubleshooting

**Brief not appearing in Discord?**
- Check webhook URL in GitHub secrets
- Verify GitHub Actions ran (check Actions tab)
- Try manual test: `python output/daily_pipeline.py`

**Want to extract Discord conversations?**
- Instructions in `discord_setup_guide.md`
- For now, system uses trending topics only
- Discord integration coming soon!

**Want to disable Mangatrek crossovers?**
- Edit `.github/workflows/daily-brief.yml`
- Set `BRIEF_CROSSOVERS: false`

---

## What's Next?

**Phase 1 (Done✓):** Daily automated newspaper briefs  
**Phase 2:** Discord bot to extract conversations  
**Phase 3:** LinkedIn auto-posts (different format)  
**Phase 4:** Twitter threads from brief snippets
**Phase 5:** Substack email integration

---

## Documentation

- 📖 Full architecture: `daily_brief_automation_guide.md`
- 🤖 Discord setup: `discord_setup_guide.md`  
- 🔧 Workflow config: `.github/workflows/daily-brief.yml`

---

## Support

Questions? Check:
1. `daily_brief_automation_guide.md` - Full technical docs
2. `discord_setup_guide.md` - Discord integration help
3. GitHub Issues - Report bugs/suggestions

---

**Your Daily Brief is now live!** 🔮

Every day at 9 AM UTC, Guild members will see:
- Latest trending AI topics
- Guild member stories & achievements  
- Cross-platform opportunities
- Funny ads & announcements

Welcome to the future of Guild communications! 🎉

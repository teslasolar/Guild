# Discord Integration Setup

## Quick Setup (Webhook Only - Fastest)

This setup allows the Daily Brief to post to Discord using a webhook. No bot needed initially.

### Step 1: Create Discord Webhook

1. Go to your Guild Discord server
2. Right-click the channel where briefs should post
3. Select "Edit Channel"
4. Go to "Integrations" → "Webhooks"
5. Click "New Webhook"
6. Name it: "Daily Brief Automaton"
7. Copy the webhook URL

### Step 2: Set GitHub Secret

1. Go to Guild repository → Settings → Secrets and variables → Actions
2. Click "New repository secret"
3. Name: `DISCORD_WEBHOOK_URL`
4. Value: (paste your webhook URL)
5. Click "Add secret"

### Step 3: Trigger First Run

1. Go to repository → Actions
2. Find "Daily Guild Brief Generation" workflow
3. Click "Run workflow" → "Run workflow"
4. Wait ~2-3 minutes
5. Check Discord channel for posted brief!

---

## Full Setup (With Discord Bot - For Advanced Features)

This allows the bot to read messages and automatically extract conversations for future enhancements.

### Step 1: Create Discord Bot

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application"
3. Name: "Guild Brief Bot"
4. Go to "Bot" section
5. Click "Add Bot"
6. Copy the TOKEN (save securely!)

### Step 2: Set Bot Permissions

1. Go to OAuth2 → URL Generator
2. Select scopes:
   - `bot`
   - `applications.commands`
3. Select permissions:
   - `Send Messages`
   - `Embed Links`
   - `Read Message History`
   - `Read Messages/View Channels`
   - `Connect` (if using voice in future)
4. Copy generated URL

### Step 3: Add Bot to Server

1. In bot URL from above, go to that link
2. Select your Guild server
3. Authorize
4. Bot now appears in your server

### Step 4: Set GitHub Secrets

Set these secrets in your repository:

```
DISCORD_BOT_TOKEN=your_bot_token_here
DISCORD_WEBHOOK_URL=your_webhook_url_here
GITHUB_TOKEN=github_pat_xxxxx
```

### Step 5: Create Discord Webhook (Still Needed!)

Even with bot, you need a webhook for posting. Create as per "Quick Setup" above.

---

## Configuration

### Environment Variables

Add to your `.env` file or GitHub Secrets:

```bash
# Required
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/...

# Optional (for future bot features)
DISCORD_BOT_TOKEN=your_bot_token
GITHUB_TOKEN=your_github_token

# Pipeline settings
BRIEF_NUM_STORIES=5
BRIEF_NUM_ADS=2
BRIEF_CROSSOVERS=true
```

### Local Testing

1. Create `.env` file in repo root:
   ```
   DISCORD_WEBHOOK_URL=your_webhook_url
   ```

2. Run pipeline:
   ```bash
   python output/daily_pipeline.py
   ```

3. Check Discord channel!

---

## Example: Extracting Discord Conversations

Once bot is operational, here's how to pull conversations for articles:

```python
import discord
from discord.ext import commands
import json
from datetime import datetime, timedelta

bot = commands.Bot(command_prefix="!")

@bot.command()
async def export_brief_data(ctx):
    """Export recent conversation threads for brief generation"""
    
    # Only allow in specific channel
    if ctx.channel.name != "guild-discussions":
        await ctx.send("❌ Only available in #guild-discussions")
        return
    
    # Fetch last 100 messages
    messages = []
    async for message in ctx.channel.history(limit=100):
        # Skip bot messages and very short messages
        if message.author.bot or len(message.content) < 20:
            continue
        
        messages.append({
            "author": message.author.name,
            "content": message.content,
            "timestamp": message.created_at.isoformat(),
            "reactions": [reaction.emoji for reaction in message.reactions],
            "thread_replies": len(message.replies) if hasattr(message, 'replies') else 0
        })
    
    # Save to file
    data = {
        "exported_at": datetime.now().isoformat(),
        "num_messages": len(messages),
        "messages": messages
    }
    
    with open("output/discord_conversations.json", "w") as f:
        json.dump(data, f, indent=2)
    
    await ctx.send(f"✅ Exported {len(messages)} messages for brief generation")

# Run bot
bot.run(os.environ.get("DISCORD_BOT_TOKEN"))
```

---

## Troubleshooting

### Error: "Invalid Webhook Token"
- Webhook might have been deleted
- Create a new one in Discord channel settings
- Update `DISCORD_WEBHOOK_URL` secret

### Error: "401 Unauthorized"  
- Token/URL might be wrong
- Double-check secret values
- Webhook should look like: `https://discord.com/api/webhooks/...`

### Brief not appearing in Discord?
- Check webhook URL in GitHub secrets is correct
- Verify GitHub Actions workflow ran (check Actions tab)
- Check Discord channel permissions (bot should have access)
- Brief might be split into multiple messages if very long

### Bot not responding to commands?
- Make sure bot is in server
- Check guild ID in command
- Verify bot has "Read Messages" permission in channel

### Webhook exists but no posts?
1. Go to channel → Integrations → Webhooks
2. Click on "Daily Brief Automaton"
3. Check "Connected to:" shows correct channel
4. Try re-creating webhook if old

---

## Discord Webhook Formatting

The brief is posted in markdown format optimized for Discord:

```markdown
# 🔮 The Daily Brief — 2026-03-26

## ⚔️ Guild News

**Headline Story**
- Details here

## 🔮 Trending Topics

1. **Topic name**
   - Score: 87
   - Source: multiple

[etc...]
```

If message is too long (> 2000 chars), it's automatically split into multiple messages.

---

## API Rate Limits

- **Discord Webhook**: No rate limit (but ~1 per 6 hours recommended)
- **Discord Bot**: 50 requests/second per endpoint
- **GitHub API**: 60 requests/hour (unauthenticated), 5000/hour (authenticated)

We recommend:
- One brief posting per day (Discord)
- GitHub token for Mangatrek comparisons

---

## Webhook Rotation (Advanced)

If you want multiple briefs posted to different channels:

```python
# In daily_pipeline.py
def step_7_post_to_discord(self, brief_data: Dict) -> bool:
    webhooks = [
        os.environ.get("DISCORD_WEBHOOK_NEWS"),
        os.environ.get("DISCORD_WEBHOOK_GUILD"),
        os.environ.get("DISCORD_WEBHOOK_TRENDS"),
    ]
    
    for webhook in webhooks:
        if webhook:
            # Post brief to each
            post_to_webhook(webhook, brief_data)
```

Then set multiple secrets in GitHub Actions.

---

## Testing

### Test webhook locally:
```bash
curl -X POST "YOUR_WEBHOOK_URL" \
  -H "Content-Type: application/json" \
  -d '{"content": "🔮 Test message from Guild!"}'
```

This should appear in Discord immediately.

### Test full pipeline:
```bash
# Set webhook URL
export DISCORD_WEBHOOK_URL="your_webhook_url"

# Run pipeline
python output/daily_pipeline.py
```

Should see brief posted to Discord!

---

## Next Steps

1. ✅ Setup webhook (required)
2. ✅ Test local posting
3. ✅ Configure GitHub Actions secrets
4. ✅ Trigger first run
5. 📝 (Optional) Setup Discord bot for advanced features
6. 📝 (Optional) Customize ads and topics

Questions? Check `daily_brief_automation_guide.md` for full documentation.

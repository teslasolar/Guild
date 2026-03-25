# Guild Radar GitHub Repository Setup Guide

## 🎯 Quick Start

### 1. Create GitHub Repository
```bash
# Navigate to your Guild directory
cd /Users/kellyhohman/Guild/guild-radar

# Initialize git repository
git init
git add .
git commit -m "🔮 Initial Guild Radar implementation with Hogwarts aesthetic"

# Create repository on GitHub first, then add remote
git remote add origin https://github.com/Mysticbirdie/guild-radar.git
git push -u origin main
```

### 2. GitHub Codespace Setup
```bash
# In GitHub Codespace terminal:
git clone https://github.com/Mysticbirdie/guild-radar.git
cd guild-radar

# Install dependencies
pip install -r requirements.txt

# Create necessary directories
mkdir -p output/daily_newspaper
mkdir -p output/magical_gifs

# Run local dashboard
python radar_dashboard.py
```

### 3. Environment Variables Setup
Create `.env` file in repository root:
```bash
# Google Trends (no API key needed for basic usage)
GOOGLE_TRENDS_API_KEY=""

# Reddit API (create at https://www.reddit.com/prefs/apps)
REDDIT_CLIENT_ID="your_reddit_client_id"
REDDIT_CLIENT_SECRET="your_reddit_client_secret"
REDDIT_USER_AGENT="GuildRadar/1.0"

# OpenAI API for content generation
OPENAI_API_KEY="your_openai_api_key"

# Discord Webhook (create in Discord server settings)
DISCORD_WEBHOOK_URL="your_discord_webhook_url"

# LinkedIn API (optional)
LINKEDIN_ACCESS_TOKEN="your_linkedin_token"

# Twitter API (optional)
TWITTER_API_KEY="your_twitter_api_key"
TWITTER_API_SECRET="your_twitter_api_secret"
TWITTER_ACCESS_TOKEN="your_twitter_access_token"
TWITTER_ACCESS_TOKEN_SECRET="your_twitter_access_token_secret"
```

### 4. GitHub Actions Secrets
In your GitHub repository:
1. Go to Settings → Secrets and variables → Actions
2. Add these secrets:
   - `GOOGLE_TRENDS_API_KEY`
   - `REDDIT_CLIENT_ID`
   - `REDDIT_CLIENT_SECRET`
   - `OPENAI_API_KEY`
   - `DISCORD_WEBHOOK_URL`
   - `LINKEDIN_ACCESS_TOKEN`
   - `TWITTER_API_KEY`
   - `TWITTER_API_SECRET`
   - `TWITTER_ACCESS_TOKEN`
   - `TWITTER_ACCESS_TOKEN_SECRET`

## 🚀 Deployment Steps

### Step 1: Push to GitHub
```bash
# Add all files
git add .
git commit -m "🔮 Add complete Guild Radar implementation"
git push origin main
```

### Step 2: Enable GitHub Actions
1. Go to your repository on GitHub
2. Click "Actions" tab
3. Enable GitHub Actions if not already enabled
4. The workflow will automatically run every 30 minutes

### Step 3: Test Local Development
```bash
# In Codespace or local environment
python radar_dashboard.py

# Visit: http://localhost:5000
# Click "🔮 Scan Trends" to test scanning
# Click "📰 Generate Content" to test content generation
```

## 🌟 Key Features Implemented

### ✅ Core Scanning
- **Google Trends**: Mystical AI trend detection
- **Reddit Scanner**: Cross-platform pattern detection
- **Velocity Calculation**: Rising trend identification
- **Guild Expertise Matching**: 22 AI categories covered

### ✅ Holographic Effects
- **Crystal Ball Backgrounds**: Mystical visualization
- **Animated GIFs**: 12-frame mystical animations
- **Magical Symbols**: Stars, moons, crystals, lightning
- **Color Schemes**: Hogwarts browns, golds, mystical purples

### ✅ Content Pipeline
- **Mystical Content Generation**: Hogwarts newspaper style
- **Multi-Platform Distribution**: Discord, LinkedIn, Twitter, Substack
- **HTML Newspaper**: Parchment-style with Garamond font
- **Platform Variants**: Tailored content per platform

### ✅ Dashboard Interface
- **Hogwarts Aesthetic**: Dark theme with magical elements
- **Real-time Status**: System health monitoring
- **Interactive Controls**: Scan, generate, refresh buttons
- **Trend Display**: Volume, growth, magical signatures

## 🔧 API Integration

### Reddit API Setup
1. Go to https://www.reddit.com/prefs/apps
2. Click "Create App" or "Create Another App"
3. Select "script"
4. Note Client ID and generate Client Secret
5. Add to GitHub secrets

### OpenAI API Setup
1. Go to https://platform.openai.com/api-keys
2. Create new API key
3. Add to GitHub secrets
4. Used for mystical content generation

### Discord Webhook Setup
1. In Discord server → Server Settings → Integrations → Webhooks
2. Create new webhook
3. Copy webhook URL
4. Add to GitHub secrets

## 📊 Output Formats

### Generated Files
- `output/latest_scan.json`: Raw trend data
- `output/daily_newspaper/prophet_YYYYMMDD_HHMM.html`: Mystical newspaper
- `output/magical_gifs/*.gif`: Animated trend visualizations

### Platform Distribution
- **Discord**: Rich embeds with holographic GIFs
- **LinkedIn**: Professional mystical content
- **Twitter**: Concise mystical insights
- **Substack**: Full newspaper articles
- **HTML**: Hogwarts-style newspaper

## 🎯 Testing Strategy

### Local Testing
```bash
# Test individual components
python sources/google_trends.py
python content/holographic_effects.py
python content/mystical_content_pipeline.py

# Test full pipeline
python radar_dashboard.py
# Visit http://localhost:5000
```

### GitHub Actions Testing
1. Push changes to trigger workflow
2. Check Actions tab for workflow runs
3. Review logs for any errors
4. Verify outputs in repository files

## 🔍 Troubleshooting

### Common Issues
1. **Reddit API Rate Limits**: Add delays between requests
2. **OpenAI API Limits**: Check quota and usage
3. **GitHub Actions Timeouts**: Increase timeout in workflow
4. **Missing Dependencies**: Verify requirements.txt installation

### Debug Mode
```bash
# Enable debug logging
export DEBUG=true
python radar_dashboard.py
```

### Logs Monitoring
Check GitHub Actions logs for:
- API connection status
- Content generation success
- File creation verification
- Platform distribution results

## 🌟 Next Steps

### Phase 2 Enhancements
- Add more data sources (Hacker News, arXiv, YouTube)
- Implement cross-platform correlation
- Add performance tracking
- Create alert system for high-priority trends

### Phase 3 Features
- Automated content scheduling
- Performance analytics dashboard
- Community feedback integration
- Advanced holographic effects

## 📚 Documentation

- **API Documentation**: Inline code comments
- **User Guide**: README.md in repository
- **Architecture Spec**: guild-radar-implementation-plan.md
- **Troubleshooting**: This setup guide

## 🎉 Success Metrics

- **Coverage**: >90% of AI-related content detected
- **Accuracy**: >40% of alerts lead to content creation
- **Engagement**: >60% open rate on briefs
- **Improvement**: Monthly prediction accuracy gains

---

**Ready to deploy! 🚀**

The Guild Radar is now ready to detect mystical AI patterns and generate Hogwarts-style content across multiple platforms. The system combines cutting-edge trend detection with magical aesthetics to create unique competitive intelligence for the AI Craftspeople Guild.

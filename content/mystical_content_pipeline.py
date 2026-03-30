# Mystical Content Pipeline for Guild Radar
# Combines holographic effects with auto-generated content for multi-platform distribution

import os
import json
from datetime import datetime
import asyncio
from mistralai.client.sdk import Mistral
from content.holographic_effects import HolographicEffectGenerator

class MysticalContentPipeline:
    def __init__(self, model_name="mistral-small-latest"):
        api_key = os.environ.get("MISTRAL_API_KEY", "")
        self.client = Mistral(api_key=api_key)
        self.model_name = model_name
        self.holographic_generator = HolographicEffectGenerator()
        
    async def process_trend_batch(self, trends_data):
        """Process a batch of trends with holographic effects and content generation"""
        
        processed_content = []
        
        for trend in trends_data:
            print(f"🔮 Processing mystical trend: {trend.get('title', 'Unknown')}")
            
            # Generate holographic visualization
            holographic_image = self.holographic_generator.generate_holographic_overlay(trend)
            
            # Create animated GIF
            gif_path = f"output/magical_gifs/{self._sanitize_filename(trend.get('title', 'trend'))}.gif"
            self.holographic_generator.create_animated_holographic_gif(trend, gif_path)
            
            # Generate mystical content
            content = await self._generate_mystical_content(trend)
            
            # Create platform-specific versions
            platform_content = self._create_platform_variants(content, trend, gif_path)
            
            processed_content.append({
                'trend': trend,
                'holographic_image': holographic_image,
                'gif_path': gif_path,
                'content': content,
                'platform_variants': platform_content,
                'timestamp': datetime.now().isoformat()
            })
        
        return processed_content
    
    async def _generate_mystical_content(self, trend_data):
        """Generate Guild-style content using Mistral AI"""
        
        prompt = f"""
        You are the mystical content generator for the AI Craftspeople Guild.
        You create content in the style of the AI Craftspeople Guild's newsletter - The Daily Brief.
        
        TREND DATA:
        - Title: {trend_data.get('title', 'Unknown')}
        - Volume: {trend_data.get('volume', 0):,} searches
        - Growth Rate: {trend_data.get('growth_rate', 0)}%
        - Magical Signature: {trend_data.get('magical_signature', '🔮 Unknown energies detected')}
        - Trajectory: {trend_data.get('prediction', '🔮 Monitoring...')}
        
        Generate mystical content that:
        1. Uses magical metaphors and mystical language (crystal balls, prophecies, ancient wisdom)
        2. References AI craftspeople guild expertise and capabilities
        3. Includes practical recommendations for builders and creators
        4. Has newspaper-style formatting with clear sections
        5. Includes mystical predictions and warnings
        6. Sounds like it came from Hogwarts' magical newspaper
        
        Respond ONLY with a valid JSON object with these keys:
        headline, lead_paragraph, technical_insight, guild_recommendation, mystical_prediction, call_to_action
        """
        
        try:
            response = self.client.chat.complete(
                model=self.model_name,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1500,
                temperature=0.8
            )
            
            content_text = response.choices[0].message.content.strip()
            # Strip markdown code fences if present
            if content_text.startswith("```"):
                content_text = content_text.split("```")[1]
                if content_text.startswith("json"):
                    content_text = content_text[4:]
            
            try:
                return json.loads(content_text)
            except json.JSONDecodeError:
                return {
                    'headline': f"✨ {trend_data.get('title', 'Mystical Pattern Detected')} ✨",
                    'lead_paragraph': content_text[:300],
                    'technical_insight': "Mystical energies align with emerging AI patterns.",
                    'guild_recommendation': "Craftspeople should monitor these magical signals.",
                    'mystical_prediction': trend_data.get('prediction', '🔮 Monitoring...'),
                    'call_to_action': "Join the Guild Council to discuss further."
                }
            
        except Exception as e:
            print(f"❌ Content generation failed: {e}")
            return self._generate_fallback_content(trend_data)
    
    def _generate_fallback_content(self, trend_data):
        """Generate fallback content if AI generation fails"""
        return {
            'headline': f"✨ {trend_data.get('title', 'Mystical Pattern Detected')} ✨",
            'lead_paragraph': f"The Guild's crystal balls detect rising magical energy around {trend_data.get('title', 'this pattern')}. {trend_data.get('magical_signature', '🔮 Unknown energies detected')}",
            'technical_insight': f"With {trend_data.get('volume', 0):,} searches and {trend_data.get('growth_rate', 0)}% growth, this pattern warrants attention.",
            'guild_recommendation': "AI craftspeople should prepare content and tools addressing this emerging trend.",
            'mystical_prediction': trend_data.get('prediction', '🔮 Monitoring...'),
            'call_to_action': "Monitor the Guild Radar for updates on this mystical pattern."
        }
    
    def _create_platform_variants(self, content, trend, gif_path):
        """Create platform-specific content variants"""
        
        return {
            'discord': self._format_for_discord(content, trend, gif_path),
            'linkedin': self._format_for_linkedin(content, trend),
            'twitter': self._format_for_twitter(content, trend),
            'substack': self._format_for_substack(content, trend),
            'newspaper': self._format_for_newspaper(content, trend, gif_path)
        }
    
    def _format_for_discord(self, content, trend, gif_path):
        """Format for Discord with magical embeds"""
        return {
            'content': f"📰 **The Daily Brief** — AI Craftspeople Guild Radar Edition\n\n{content['headline']}\n\n{content['lead_paragraph']}\n\n{content['guild_recommendation']}\n\n{content['call_to_action']}",
            'embed': {
                'title': '✨ Guild Radar Mystical Alert ✨',
                'description': content['technical_insight'],
                'color': 0x8b4513,  # Hogwarts brown
                'fields': [
                    {'name': '🔮 Magical Signature', 'value': trend.get('magical_signature', '🔮 Unknown'), 'inline': True},
                    {'name': '📊 Search Volume', 'value': f"{trend.get('volume', 0):,}", 'inline': True},
                    {'name': '📈 Growth Rate', 'value': f"{trend.get('growth_rate', 0)}%", 'inline': True},
                    {'name': '🔮 Prediction', 'value': trend.get('prediction', '🔮 Monitoring...'), 'inline': False}
                ],
                'footer': {'text': 'Generated by Guild Radar Mystical Engine'},
                'image': {'url': f"attachment://{self._sanitize_filename(trend.get('title', 'trend'))}.gif"}
            }
        }
    
    def _format_for_linkedin(self, content, trend):
        """Format for LinkedIn with professional mystical tone"""
        return {
            'title': f'🔮 {content["headline"]}',
            'content': f'''**Guild Radar Intelligence Report**

{content["lead_paragraph"]}

**Technical Analysis:**
{content["technical_insight"]}

**Guild Recommendation:**
{content["guild_recommendation"]}

**Mystical Prediction:**
{content["mystical_prediction"]}

**Key Metrics:**
• Search Volume: {trend.get('volume', 0):,}
• Growth Rate: {trend.get('growth_rate', 0)}%
• Pattern Signature: {trend.get('magical_signature', '🔮 Unknown')}

{content["call_to_action"]}

#AITrends #GuildIntelligence #AIcraftspeople #MysticalAI #EmergingTech'''
        }
    
    def _format_for_twitter(self, content, trend):
        """Format for Twitter with mystical brevity"""
        headline = content['headline'][:100]  # Twitter limit
        insight = content['technical_insight'][:200]
        
        return {
            'text': f'''🔮 {headline}

{insight}

📊 Volume: {trend.get('volume', 0):,} | 📈 Growth: {trend.get('growth_rate', 0)}%

{content["call_to_action"]}

#GuildRadar #AITrends #AIcraftspeople #MysticalAI'''
        }
    
    def _format_for_substack(self, content, trend):
        """Format for Substack with mystical newspaper style"""
        return {
            'title': content['headline'],
            'content': f'''
# {content['headline']}

*Generated by Guild Radar Mystical Engine*

{content['lead_paragraph']}

## Technical Analysis
{content['technical_insight']}

## Guild Recommendation
{content['guild_recommendation']}

## Mystical Prediction
{content['mystical_prediction']}

---

### Trend Metrics
- **Search Volume**: {trend.get('volume', 0):,}
- **Growth Rate**: {trend.get('growth_rate', 0)}%
- **Magical Signature**: {trend.get('magical_signature', '🔮 Unknown')}
- **Trajectory**: {trend.get('prediction', '🔮 Monitoring...')}

{content['call_to_action']}

---
*This mystical analysis was generated by the Guild Radar's crystal ball intelligence system. For more magical insights, join the AI Craftspeople Guild.*'''
        }
    
    def _format_for_newspaper(self, content, trend, gif_path):
        """Format for Hogwarts newspaper HTML"""
        return f"""
        <div class="newspaper-article">
            <h2>🔮 {content['headline']}</h2>
            <p class="lead">{content['lead_paragraph']}</p>
            
            <div class="magical-visualization">
                <img src="{gif_path}" alt="Mystical Trend Visualization" class="trend-gif">
            </div>
            
            <h3>📜 Technical Analysis</h3>
            <p>{content['technical_insight']}</p>
            
            <h3>🔧 Guild Recommendation</h3>
            <p>{content['guild_recommendation']}</p>
            
            <h3>🔮 Mystical Prediction</h3>
            <p>{content['mystical_prediction']}</p>
            
            <div class="trend-metrics">
                <span class="metric">📊 Volume: {trend.get('volume', 0):,}</span>
                <span class="metric">📈 Growth: {trend.get('growth_rate', 0)}%</span>
                <span class="metric">🔮 {trend.get('magical_signature', '🔮 Unknown')}</span>
            </div>
            
            <p class="call-to-action">{content['call_to_action']}</p>
        </div>
        """
    
    def _sanitize_filename(self, filename):
        """Sanitize filename for file system"""
        import re
        # Remove special characters, keep alphanumeric and spaces
        filename = re.sub(r'[^\w\s-]', '', filename)
        # Replace spaces with underscores
        filename = re.sub(r'[-\s]+', '_', filename)
        # Remove emojis and special characters
        filename = ''.join(c for c in filename if c.isalnum() or c in ['_', '-'])
        return filename[:50]  # Limit length
    
    async def generate_daily_newspaper(self, processed_trends):
        """Generate complete daily newspaper with holographic effects"""
        
        newspaper_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>✨ The Daily Brief — AI Craftspeople Guild Radar Edition ✨</title>
            <style>
                body {{
                    background: linear-gradient(135deg, #2c1810 0%, #8b4513 100%);
                    font-family: 'Garamond', 'Times New Roman', serif;
                    color: #f4e4c1;
                    line-height: 1.6;
                    margin: 0;
                    padding: 20px;
                }}
                .newspaper {{
                    max-width: 800px;
                    margin: 0 auto;
                    background: #f9f6e2;
                    border: 2px solid #8b4513;
                    box-shadow: 0 0 20px rgba(0,0,0,0.3);
                }}
                .header {{
                    text-align: center;
                    border-bottom: 3px solid #8b4513;
                    padding: 20px;
                    background: #2c1810;
                    color: #f4e4c1;
                }}
                .title {{
                    font-size: 36px;
                    font-weight: bold;
                    margin: 0;
                    text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
                }}
                .content {{
                    columns: 2;
                    column-gap: 20px;
                    padding: 20px;
                    text-align: justify;
                }}
                .newspaper-article {{
                    break-inside: avoid;
                    margin-bottom: 20px;
                    border-bottom: 1px solid #8b4513;
                    padding-bottom: 20px;
                }}
                .newspaper-article h2 {{
                    color: #2c1810;
                    font-size: 18px;
                    margin-bottom: 10px;
                }}
                .trend-gif {{
                    width: 100%;
                    max-width: 200px;
                    height: auto;
                    border: 2px solid #8b4513;
                    margin: 10px 0;
                }}
                .trend-metrics {{
                    font-size: 12px;
                    color: #8b4513;
                    margin: 10px 0;
                }}
                .metric {{
                    display: inline-block;
                    margin-right: 15px;
                }}
                .magical-seal {{
                    width: 100px;
                    height: 100px;
                    border: 3px solid #8b4513;
                    border-radius: 50%;
                    margin: 20px auto;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-size: 12px;
                    background: #2c1810;
                }}
                .auto-generated-notice {{
                    font-style: italic;
                    color: #8b4513;
                    text-align: center;
                    margin-top: 30px;
                    padding: 20px;
                    border-top: 1px solid #8b4513;
                }}
            </style>
        </head>
        <body>
            <div class="newspaper">
                <div class="header">
                    <h1 class="title">✨ The Daily Brief ✨</h1>
                    <p>AI Craftspeople Guild Radar Edition | {datetime.now().strftime('%B %d, %Y')}</p>
                    <p>Generated by Guild Radar Mystical Engine</p>
                </div>
                
                <div class="content">
        """
        
        # Add all processed trends
        for trend_data in processed_trends:
            newspaper_html += trend_data['platform_variants']['newspaper']
        
        newspaper_html += f"""
                </div>
                
                <div class="magical-seal">
                    🦉✨
                </div>
                
                <div class="auto-generated-notice">
                    <em>Auto-generated by Guild Radar Mystical Engine • Pattern Recognition by AI Crystal Ball • Holographic Visualizations by Mystical Effects Generator</em>
                </div>
            </div>
        </body>
        </html>
        """
        
        # Save newspaper
        newspaper_path = f"output/daily_newspaper/prophet_{datetime.now().strftime('%Y%m%d_%H%M')}.html"
        
        os.makedirs(os.path.dirname(newspaper_path), exist_ok=True)
        with open(newspaper_path, 'w', encoding='utf-8') as f:
            f.write(newspaper_html)
        
        print(f"📰 Generated mystical newspaper: {newspaper_path}")
        return newspaper_path

if __name__ == "__main__":
    # Example usage
    pipeline = MysticalContentPipeline("Phi-3-mini-4k-instruct")
    
    sample_trends = [
        {
            'title': '✨ AI Crystal Ball Technology ✨',
            'volume': 15000,
            'growth_rate': 75,
            'magical_signature': '🔮 Crystal ball shows rising energy',
            'prediction': '🚀 Ascending to stratosphere'
        },
        {
            'title': '🌟 Mystical Neural Networks 🌟',
            'volume': 8000,
            'growth_rate': 45,
            'magical_signature': '⚡ Lightning bolt of innovation detected',
            'prediction': '📈 Rising rapidly - CONTENT NEEDED'
        }
    ]
    
    async def main():
        processed = await pipeline.process_trend_batch(sample_trends)
        newspaper = await pipeline.generate_daily_newspaper(processed)
        print("✨ Mystical content pipeline complete!")
    
    asyncio.run(main())

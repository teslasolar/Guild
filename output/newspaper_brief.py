"""Enhanced newspaper brief generator for Guild Daily."""
import os
import sys
from datetime import datetime
from typing import List, Dict, Optional

# Handle imports whether called from root or from output directory
try:
    from output.story_generator import StoryGenerator
    from output.guild_ads import GuildAds
    from output.discord_extractor import DiscordConversationExtractor
    from output.mangatrek_comparator import MangatrekComparator
except ImportError:
    from story_generator import StoryGenerator
    from guild_ads import GuildAds
    from discord_extractor import DiscordConversationExtractor
    from mangatrek_comparator import MangatrekComparator


class NewspaperBriefGenerator:
    """Generate complete newspaper-style Daily Brief with stories, ads, and crossovers."""
    
    def __init__(self):
        """Initialize all components."""
        self.story_gen = StoryGenerator()
        self.ads = GuildAds()
        self.discord_extractor = DiscordConversationExtractor()
        self.mangatrek = MangatrekComparator()
    
    def generate_header(self, date: Optional[str] = None) -> str:
        """Generate newspaper masthead."""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        header = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║                    🔮 THE DAILY BRIEF 🔮                                     ║
║                  AI CRAFTSPEOPLE GUILD RADAR EDITION                        ║
║                                                                              ║
║        "Every craft deepens; every discovery multiplies." - Founder1       ║
║                                                                              ║
║                        {date} | GUILD EDITION                                │
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""
        return header
    
    def generate_toc(self, num_stories: int, has_crossovers: bool = False) -> str:
        """Generate table of contents."""
        toc = f"""
TABLE OF CONTENTS
─────────────────────────────────────────────────────────────────────────────

⚔️  GUILD NEWS.................................. {num_stories} stories
🔮 RADAR TRENDS................................. Emerging AI topics  
🤝 CROSSOVER OPPORTUNITIES ..................... {"Yes" if has_crossovers else "Upcoming"}
📢 GUILD ANNOUNCEMENTS .......................... Community updates
🛍️  MARKETPLACE .................................. Featured sponsors

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

"""
        return toc
    
    def generate_main_stories(self, stories: List[Dict]) -> str:
        """Generate main stories section."""
        lines = ["\n⚔️  GUILD NEWS & BREAKTHROUGH DISCOVERIES", "-" * 74 + "\n"]
        
        for i, story in enumerate(stories, 1):
            lines.append(self.story_gen.format_story(story, "newspaper"))
            if i < len(stories):
                lines.append("")
                lines.append("─" * 80)
                lines.append("")
        
        return "\n".join(lines)
    
    def generate_radar_section(self, topics: List[Dict], max_topics: int = 5) -> str:
        """Generate radar trends section."""
        lines = ["\n🔮 RADAR TRENDING TOPICS", "-" * 74 + "\n"]
        
        for i, topic in enumerate(topics[:max_topics], 1):
            title = topic.get("title", "Unknown")
            score = topic.get("score", 0)
            source = topic.get("source", "multiple")
            
            # Create a visual bar for score
            bar_length = int(score / 100 * 50)
            bar = "█" * bar_length + "░" * (50 - bar_length)
            
            lines.append(f"{i}. {title}")
            lines.append(f"   Trend Score: [{bar}] {score:.0f}")
            lines.append(f"   Source: {source}")
            lines.append("")
        
        return "\n".join(lines)
    
    def generate_crossover_section(self, crossovers: List[Dict]) -> str:
        """Generate Mangatrek crossover opportunities section."""
        if not crossovers:
            return ""
        
        lines = ["\n🤝 MANGATREK CROSSOVER OPPORTUNITIES", "-" * 74 + "\n"]
        
        for i, co in enumerate(crossovers, 1):
            lines.append(f"{i}. {co['guild_topic']}")
            lines.append(f"   Relevance: {co['relevance_score']:.0f}/100")
            lines.append(f"   Angle: {co['crossover_angle']}")
            if co.get('mangatrek_keywords'):
                lines.append(f"   Keywords: {', '.join(co['mangatrek_keywords'][:3])}")
            lines.append("")
        
        return "\n".join(lines)
    
    def generate_announcements(self) -> str:
        """Generate Guild announcements section."""
        lines = ["\n📢 GUILD ANNOUNCEMENTS", "-" * 74 + "\n"]
        
        today = datetime.now().strftime("%A, %B %d, %Y")
        lines.append(f"Date: {today}")
        lines.append("")
        lines.append("Today's Spotlight:")
        lines.append("• Join the Discord for real-time discussions")
        lines.append("• Check the GitHub repos for latest builds")
        lines.append("• Comment 🔥 on trending topics to upvote")
        lines.append("")
        
        return "\n".join(lines)
    
    def generate_footer(self) -> str:
        """Generate newspaper footer."""
        footer = """

╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║                      THE DAILY BRIEF — GUILD EDITION                       ║
║                                                                              ║
║  Discord: [Guild Server] | GitHub: [guild repos] | Website: [site]         ║  
║  Questions? Reply to this message or visit #feedback on Discord             ║
║                                                                              ║
║          "We build, we learn, we craft together." - The Collective         ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""
        return footer
    
    def create_full_brief(
        self,
        stories: List[Dict],
        topics: List[Dict],
        crossovers: Optional[List[Dict]] = None,
        daily_ads: Optional[List[Dict]] = None,
        date: Optional[str] = None,
        include_ads: bool = True
    ) -> str:
        """Generate complete newspaper brief."""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        if daily_ads is None:
            daily_ads = self.ads.get_daily_ads(2, date)
        
        brief = []
        
        # Header
        brief.append(self.generate_header(date))
        
        # TOC
        brief.append(self.generate_toc(
            num_stories=len(stories),
            has_crossovers=bool(crossovers)
        ))
        
        # Main stories
        if stories:
            brief.append(self.generate_main_stories(stories))
        
        # Radar section
        if topics:
            brief.append(self.generate_radar_section(topics))
        
        # Crossover opportunities
        if crossovers:
            brief.append(self.generate_crossover_section(crossovers))
        
        # Ads (if enabled)
        if include_ads and daily_ads:
            brief.append(self.ads.format_ad_page(daily_ads, "newspaper"))
        
        # Announcements
        brief.append(self.generate_announcements())
        
        # Footer
        brief.append(self.generate_footer())
        
        return "\n".join(brief)
    
    def create_markdown_brief(
        self,
        stories: List[Dict],
        topics: List[Dict],
        crossovers: Optional[List[Dict]] = None,
        date: Optional[str] = None
    ) -> str:
        """Generate markdown version for Discord/web."""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        md = []
        
        md.append(f"# 🔮 The Daily Brief — {date}\n")
        md.append("**AI Craftspeople Guild Radar Edition**\n")
        
        # Stories
        if stories:
            md.append("## ⚔️ Guild News\n")
            for story in stories:
                md.append(self.story_gen.format_story(story, "markdown"))
        
        # Radar
        if topics:
            md.append("## 🔮 Trending Topics\n")
            for i, topic in enumerate(topics[:5], 1):
                md.append(f"**{i}. {topic.get('title', 'Unknown')}**")
                md.append(f"- Score: {topic.get('score', 0):.0f}")
                md.append(f"- Source: {topic.get('source', 'multiple')}\n")
        
        # Crossovers
        if crossovers:
            md.append("## 🤝 Mangatrek Crossovers\n")
            for co in crossovers[:3]:
                md.append(f"**{co['guild_topic']}**")
                md.append(f"- Relevance: {co['relevance_score']:.0f}/100")
                md.append(f"- Angle: {co['crossover_angle']}\n")
        
        md.append(f"---\n*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")
        
        return "\n".join(md)
    
    def save_brief(self, brief: str, date: Optional[str] = None, 
                   format_type: str = "txt") -> str:
        """Save brief to file."""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        os.makedirs("output/briefs", exist_ok=True)
        
        ext = "txt" if format_type == "txt" else "md"
        filename = f"output/briefs/{date}.{ext}"
        
        with open(filename, "w") as f:
            f.write(brief)
        
        return filename


# Example usage
if __name__ == "__main__":
    gen = NewspaperBriefGenerator()
    
    # Sample data
    sample_stories = [
        gen.story_gen.create_story(
            content="Guild ships revolutionary holographic effects for radar dashboard",
            author="Knight1",
            story_type="breakthrough",
            tags=["visualization", "ui", "performance"]
        )
    ]
    
    sample_topics = [
        {"title": "Multimodal LLM Advances", "score": 89, "source": "ArXiv"},
        {"title": "Efficient Model Quantization", "score": 76, "source": "HackerNews"},
    ]
    
    # Generate full brief
    brief = gen.create_full_brief(
        stories=sample_stories,
        topics=sample_topics,
        include_ads=True
    )
    
    print(brief)
    
    # Also save markdown version
    md_brief = gen.create_markdown_brief(
        stories=sample_stories,
        topics=sample_topics
    )
    
    print("\n\n" + "="*80 + "\nMARKDOWN VERSION:\n")
    print(md_brief)

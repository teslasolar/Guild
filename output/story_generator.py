"""Generate newspaper-style stories from Discord conversations and trends."""
import json
import re
from datetime import datetime
from typing import List, Dict, Optional, Tuple


class StoryGenerator:
    """Convert conversations and topics into newspaper stories."""
    
    def __init__(self):
        """Initialize story generator."""
        self.headline_templates = {
            "feature": "{topic} BREAKS NEW GROUND IN {domain}",
            "release": "{topic} GUILD RELEASES {feature}!",
            "discovery": "GUILD UNCOVERS {topic} IN AI RESEARCH",
            "collaboration": "{topic} {guild_members} COLLABORATE ON NEW {project}",
            "breakthrough": "BREAKTHROUGH: {topic} TRANSFORMS {domain}",
            "investigation": "GUILD INVESTIGATES {topic} - HERE'S WHAT WE FOUND",
            "warning": "ATTENTION: {topic} THREAT EMERGES IN {domain}",
            "celebration": "GUILD CELEBRATES {achievement} - {topic} MILESTONE"
        }
        
        self.byline_templates = [
            "Guild Correspondent",
            "Staff Reporter",
            "Contributing Writer",
            "AI Analyst",
            "Guild Investigator",
            "Tech Scout",
            "Craft Correspondent"
        ]
    
    def extract_headline_topic(self, content: str) -> Tuple[str, str]:
        """
        Extract main topic and domain from content.
        Returns (topic, domain)
        """
        # Extract capitalized phrases
        caps = re.findall(r'\b[A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+)*\b', content)
        topic = caps[0] if caps else content.split()[0].title()
        
        # Infer domain
        domain_keywords = {
            "llm": "Language Models",
            "ai": "Artificial Intelligence",
            "neural": "Deep Learning",
            "code": "Software Engineering",
            "bot": "Automation",
            "model": "Machine Learning",
            "training": "AI Training",
            "inference": "AI Inference",
            "gpu": "High Performance Computing",
            "pipeline": "Data Processing",
            "craft": "AI Craftspeople",
        }
        
        domain = "AI"
        for keyword, domain_name in domain_keywords.items():
            if keyword.lower() in content.lower():
                domain = domain_name
                break
        
        return topic, domain
    
    def generate_headline(self, content: str, story_type: str = "feature") -> str:
        """Generate a newspaper headline from content."""
        topic, domain = self.extract_headline_topic(content)
        
        template = self.headline_templates.get(story_type, "{topic} GUILD UPDATES")
        headline = template.format(
            topic=topic,
            domain=domain,
            feature=topic.upper(),
            guild_members="KNIGHTS",
            project="PROJECT",
            achievement="MILESTONE"
        )
        
        return headline.upper()
    
    def generate_byline(self, author: Optional[str] = None) -> str:
        """Generate a byline."""
        import random
        title = random.choice(self.byline_templates)
        
        if author:
            return f"{author}, {title}"
        
        return f"Guild Editor, {title}"
    
    def summarize_conversation(self, thread: List[Dict], max_length: int = 200) -> str:
        """Summarize a conversation thread into a brief paragraph."""
        # Collect significant messages
        messages = []
        
        for msg in thread:
            content = msg.get("content", "")
            if len(content) > 30:  # Skip very short messages
                messages.append(content)
        
        if not messages:
            return "An important discussion took place."
        
        # Take key messages
        key_messages = messages[:3]  # First 3 substantive messages
        summary = " ".join(key_messages)
        
        # Trim to max length
        if len(summary) > max_length:
            summary = summary[:max_length].rsplit(" ", 1)[0] + "..."
        
        return summary
    
    def create_story(
        self,
        content: str,
        author: Optional[str] = None,
        story_type: str = "feature",
        summary: Optional[str] = None,
        date: Optional[str] = None,
        tags: Optional[List[str]] = None
    ) -> Dict:
        """Create a newspaper story."""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        headline = self.generate_headline(content, story_type)
        byline = self.generate_byline(author)
        
        if summary is None:
            summary = self.summarize_conversation([{"content": content}])
        
        story = {
            "headline": headline,
            "byline": byline,
            "summary": summary,
            "content": content,
            "type": story_type,
            "date": date,
            "author": author or "Guild Staff",
            "tags": tags or [],
            "generated_at": datetime.now().isoformat()
        }
        
        return story
    
    def format_story(self, story: Dict, style: str = "newspaper") -> str:
        """Format a story for display."""
        if style == "newspaper":
            lines = []
            lines.append("")
            lines.append("╔" + "═" * 78 + "╗")
            lines.append("║ " + story["headline"].center(76) + " ║")
            lines.append("╠" + "═" * 78 + "╣")
            lines.append("║ " + story["byline"].ljust(76) + " ║")
            lines.append("║ " + f"Published: {story['date']}".ljust(76) + " ║")
            lines.append("╠" + "═" * 78 + "╣")
            
            # Wrap content
            content = story["summary"]
            while len(content) > 72:
                idx = 72
                while idx > 0 and content[idx] != ' ':
                    idx -= 1
                lines.append("║ " + content[:idx].ljust(76) + " ║")
                content = content[idx+1:]
            if content:
                lines.append("║ " + content.ljust(76) + " ║")
            
            lines.append("╚" + "═" * 78 + "╝")
            return "\n".join(lines)
        
        elif style == "markdown":
            md = f"""
# {story['headline']}

**{story['byline']}** | {story['date']}

{story['summary']}

---
"""
            return md
        
        elif style == "html":
            html = f'''
<div style="font-family: serif; max-width: 600px; margin: 20px auto; padding: 20px; 
            border: 3px solid #2d1b00; background-color: #faf6f1;">
    <div style="font-size: 24px; font-weight: bold; color: #2d1b00; text-align: center; 
                margin-bottom: 10px;">
        {story['headline']}
    </div>
    <div style="text-align: center; color: #5c3d2e; font-size: 12px; margin-bottom: 15px;">
        <div>{story['byline']}</div>
        <div>{story['date']}</div>
    </div>
    <div style="font-size: 14px; color: #1a1a1a; line-height: 1.6;">
        {story['summary']}
    </div>
</div>
'''
            return html
        
        return str(story)
    
    def create_stories_from_conversations(
        self,
        conversations: List[Dict],
        max_stories: int = 5
    ) -> List[Dict]:
        """Create multiple stories from conversation threads."""
        stories = []
        
        for i, conv_data in enumerate(conversations[:max_stories]):
            thread = conv_data.get("thread", [])
            first_msg = thread[0] if thread else {}
            
            topics = conv_data.get("topics", [])
            story_types = ["feature", "breakthrough", "discovery", "investigation"]
            story_type = story_types[i % len(story_types)]
            
            content = first_msg.get("content", "Guild activity")
            author = first_msg.get("author", "Knight")
            
            story = self.create_story(
                content=content,
                author=author,
                story_type=story_type,
                tags=topics
            )
            stories.append(story)
        
        return stories
    
    def format_stories_page(self, stories: List[Dict], title: str = "GUILD NEWS", 
                           style: str = "newspaper") -> str:
        """Format multiple stories as a newspaper page."""
        lines = []
        
        if style == "newspaper":
            lines.append("╔" + "═" * 78 + "╗")
            lines.append("║" + title.center(78) + "║")
            lines.append("╚" + "═" * 78 + "╝")
            
            for story in stories:
                lines.append(self.format_story(story, style))
        
        elif style == "markdown":
            lines.append(f"# {title}\n")
            for story in stories:
                lines.append(self.format_story(story, style))
        
        elif style == "html":
            lines.append(f"<h1 style='text-align: center; font-family: serif; color: #2d1b00;'>{title}</h1>")
            for story in stories:
                lines.append(self.format_story(story, style))
        
        return "\n".join(lines)


# Example usage
if __name__ == "__main__":
    gen = StoryGenerator()
    
    # Create a sample story
    story = gen.create_story(
        content="We just shipped revolutionary AI model optimization that runs 3x faster!",
        author="Knight1",
        story_type="breakthrough",
        tags=["ai", "optimization", "performance"]
    )
    
    print(gen.format_story(story, "newspaper"))
    print("\n" + "="*80 + "\n")
    print(gen.format_story(story, "markdown"))

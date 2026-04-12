"""Extract conversations from Discord for article generation."""
import os
import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional


class DiscordConversationExtractor:
    """Extract and structure Discord conversations for article generation."""
    
    def __init__(self, bot_token: Optional[str] = None):
        """Initialize with optional Discord bot token."""
        self.bot_token = bot_token or os.environ.get("DISCORD_BOT_TOKEN", "")
        self.conversations = []
    
    def parse_conversation_data(self, messages: List[Dict]) -> List[Dict]:
        """
        Parse raw Discord message data into conversation threads.
        
        Expected format:
        [
            {
                "author": "username",
                "content": "message text",
                "timestamp": "2026-03-26T10:30:00",
                "reactions": ["👍", "🔥"],
                "thread_replies": 5
            }
        ]
        """
        conversations = []
        current_thread = []
        
        for msg in messages:
            if msg.get("thread_replies", 0) > 0:
                # Start of a conversation thread
                if current_thread:
                    conversations.append(current_thread)
                current_thread = [msg]
            elif current_thread:
                # Add to current thread
                current_thread.append(msg)
            else:
                # Standalone message
                conversations.append([msg])
        
        if current_thread:
            conversations.append(current_thread)
        
        self.conversations = conversations
        return conversations
    
    def extract_key_topics(self, thread: List[Dict]) -> List[str]:
        """Extract key topics from a conversation thread."""
        topics = []
        
        for msg in thread:
            content = msg.get("content", "").lower()
            
            # Simple topic extraction (can be enhanced with NLP)
            keywords = [
                "guild", "ai", "craft", "build", "code", "feature",
                "bug", "demo", "release", "update", "improvement",
                "llm", "model", "training", "inference", "optimization",
                "discord", "automation", "integration"
            ]
            
            for kw in keywords:
                if kw in content:
                    topics.append(kw)
        
        return list(set(topics))  # unique topics
    
    def score_conversation(self, thread: List[Dict]) -> float:
        """Score conversation for newsworthy content (0-100)."""
        score = 0.0
        
        # Number of messages
        num_msgs = len(thread)
        score += min(num_msgs * 5, 20)  # Up to 20 points for engagement
        
        # Total reactions
        total_reactions = sum(len(msg.get("reactions", [])) for msg in thread)
        score += min(total_reactions * 2, 20)  # Up to 20 points
        
        # Keywords bonus
        topics = self.extract_key_topics(thread)
        if "build" in topics or "feature" in topics or "release" in topics:
            score += 15
        if "bug" in topics or "error" in topics:
            score += 5
        if "guild" in topics:
            score += 20
        
        # Recency
        first_msg = thread[0]
        timestamp_str = first_msg.get("timestamp", "")
        try:
            msg_time = datetime.fromisoformat(timestamp_str)
            age_hours = (datetime.now() - msg_time).total_seconds() / 3600
            if age_hours < 24:
                score += 15
            elif age_hours < 48:
                score += 10
        except:
            pass
        
        return min(score, 100)
    
    def get_top_conversations(self, num: int = 5) -> List[Dict]:
        """Get top conversations ranked by news value."""
        scored = []
        
        for thread in self.conversations:
            score = self.score_conversation(thread)
            first_msg = thread[0]
            
            scored.append({
                "thread": thread,
                "score": score,
                "topics": self.extract_key_topics(thread),
                "first_author": first_msg.get("author", "Unknown"),
                "first_message": first_msg.get("content", "")[:100],
                "num_messages": len(thread),
                "timestamp": first_msg.get("timestamp", "")
            })
        
        # Sort by score
        scored.sort(key=lambda x: x["score"], reverse=True)
        
        return scored[:num]
    
    def format_conversation_for_article(self, thread: List[Dict], 
                                       max_messages: int = 5) -> str:
        """Format a conversation thread into article text."""
        lines = []
        
        # Header
        first_msg = thread[0]
        lines.append(f"**{first_msg.get('author', 'Unknown')} started:**")
        lines.append(f"_{first_msg.get('content', '')}_\n")
        
        # Key messages
        key_replies = sorted(
            thread[1:],
            key=lambda x: len(x.get("reactions", [])),
            reverse=True
        )[:max_messages-1]
        
        for msg in key_replies:
            author = msg.get("author", "Unknown")
            content = msg.get("content", "")[:200]
            reactions = msg.get("reactions", [])
            reaction_str = " ".join(reactions) if reactions else ""
            
            lines.append(f"**{author}**: {content}")
            if reaction_str:
                lines.append(f"_{reaction_str}_")
            lines.append("")
        
        return "\n".join(lines)
    
    def export_conversations(self, filepath: str) -> str:
        """Export extracted conversations to JSON."""
        data = {
            "extracted_at": datetime.now().isoformat(),
            "num_conversations": len(self.conversations),
            "conversations": [
                {
                    "score": self.score_conversation(thread),
                    "topics": self.extract_key_topics(thread),
                    "num_messages": len(thread),
                    "messages": thread
                }
                for thread in self.conversations
            ]
        }
        
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
        
        return filepath


# Example usage / test data
if __name__ == "__main__":
    # Sample conversation data
    sample_messages = [
        {
            "author": "Knight1",
            "content": "We just shipped the new holographic effects for the radar!",
            "timestamp": datetime.now().isoformat(),
            "reactions": ["🎉", "🔥", "✨"],
            "thread_replies": 4
        },
        {
            "author": "Knight3",
            "content": "That's amazing! How did you handle the performance?",
            "timestamp": datetime.now().isoformat(),
            "reactions": ["👍"],
            "thread_replies": 0
        },
        {
            "author": "Knight1",
            "content": "We used GPU acceleration with Vulkan. Smooth 60fps on the dashboard.",
            "timestamp": datetime.now().isoformat(),
            "reactions": ["🚀"],
            "thread_replies": 0
        },
    ]
    
    extractor = DiscordConversationExtractor()
    extractor.parse_conversation_data([sample_messages])
    
    top = extractor.get_top_conversations(1)
    print(f"Top conversation score: {top[0]['score']}")
    print(extractor.format_conversation_for_article(sample_messages))

"""Compare Guild topics with Mangatrek repository for cross-repo content."""
import json
import requests
from typing import List, Dict, Optional
from datetime import datetime


class MangatrekComparator:
    """Compare Guild trends with Mangatrek project topics for relevance."""
    
    def __init__(self, mangatrek_repo: str = "Mysticbirdie/Mangatrek"):
        """Initialize with Mangatrek repository reference."""
        self.mangatrek_repo = mangatrek_repo
        self.github_api = "https://api.github.com/repos"
        self.mangatrek_topics = []
        self.token = None  # Optional GitHub token for API limits
    
    def set_github_token(self, token: str):
        """Set GitHub API token for authenticated requests."""
        self.token = token
    
    def fetch_mangatrek_readme(self) -> Optional[str]:
        """Fetch Mangatrek README to understand project."""
        url = f"{self.github_api}/{self.mangatrek_repo}/contents/README.md"
        headers = {}
        
        if self.token:
            headers["Authorization"] = f"token {self.token}"
        
        try:
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                content = response.json().get("content", "")
                # Decode base64
                import base64
                if content:
                    return base64.b64decode(content).decode('utf-8')
            return None
        except Exception as e:
            print(f"Error fetching Mangatrek README: {e}")
            return None
    
    def extract_mangatrek_keywords(self, readme: str) -> List[str]:
        """Extract key topics from Mangatrek README."""
        keywords = set()
        
        # Simple keyword extraction
        key_terms = [
            "manga", "anime", "scraping", "crawler", "data collection",
            "trending", "popular", "series", "chapters", "weekly",
            "reader", "recommendation", "trending", "statistics",
            "platform", "source", "integration", "api"
        ]
        
        readme_lower = readme.lower()
        for term in key_terms:
            if term in readme_lower:
                keywords.add(term)
        
        # Extract headings (often all caps or title case)
        import re
        headings = re.findall(r'^#+\s+(.+)$', readme, re.MULTILINE)
        for heading in headings:
            keywords.add(heading.lower())
        
        return sorted(list(keywords))
    
    def compute_topic_relevance(self, guild_topic: str, mangatrek_keywords: List[str]) -> float:
        """
        Compute relevance between Guild topic and Mangatrek.
        Returns score 0-100.
        """
        score = 0.0
        guild_lower = guild_topic.lower()
        
        # Direct keyword match
        for kw in mangatrek_keywords:
            if kw.lower() in guild_lower or guild_lower in kw.lower():
                score += 30
        
        # Semantic similarity
        shared_concepts = {
            "trending": ["trending", "popular", "emerging", "viral", "rising"],
            "data": ["scraping", "collection", "gathering", "extraction", "mining"],
            "automation": ["automation", "scheduled", "daily", "periodic", "cron"],
            "distribution": ["posting", "sharing", "distribution", "publish", "broadcast"],
            "ranking": ["scoring", "ranking", "rating", "rating", "evaluation"]
        }
        
        for concept, keywords in shared_concepts.items():
            for kw in keywords:
                if kw.lower() in guild_lower:
                    score += 10
        
        # General relevance to both being content/data projects
        if any(term in guild_lower for term in ["radar", "trend", "trend discovery", "scanning"]):
            score += 15
        
        return min(score, 100)
    
    def find_crossover_opportunities(
        self,
        guild_topics: List[Dict],
        mangatrek_keywords: Optional[List[str]] = None
    ) -> List[Dict]:
        """Find topics that could be interesting for both projects."""
        
        if mangatrek_keywords is None:
            readme = self.fetch_mangatrek_readme()
            if readme:
                mangatrek_keywords = self.extract_mangatrek_keywords(readme)
            else:
                # Fallback keywords
                mangatrek_keywords = ["trending", "data", "scraping", "anime", "manga"]
        
        crossovers = []
        
        for topic in guild_topics:
            title = topic.get("title", "")
            topic_str = title.lower()
            
            # Boost score if topic mentions data collection or trending
            boost = 0
            if any(term in topic_str for term in ["data", "trend", "popular", "emerging"]):
                boost = 20
            
            relevance = self.compute_topic_relevance(title, mangatrek_keywords) + boost
            
            if relevance > 30:  # Only significant crossovers
                crossovers.append({
                    "guild_topic": title,
                    "relevance_score": min(relevance, 100),
                    "mangatrek_keywords": [
                        kw for kw in mangatrek_keywords 
                        if kw.lower() in topic_str
                    ],
                    "crossover_angle": self.suggest_crossover_angle(
                        title, 
                        mangatrek_keywords
                    )
                })
        
        # Sort by relevance
        crossovers.sort(key=lambda x: x["relevance_score"], reverse=True)
        return crossovers
    
    def suggest_crossover_angle(self, guild_topic: str, mangatrek_keywords: List[str]) -> str:
        """Suggest an angle for presenting Guild topic to Mangatrek audience."""
        topic_lower = guild_topic.lower()
        
        if "trend" in topic_lower or "trending" in topic_lower or "popular" in topic_lower:
            return f"How {guild_topic} could apply to trending content discovery"
        elif "data" in topic_lower or "scrape" in topic_lower:
            return f"Data extraction and collection techniques from {guild_topic}"
        elif "automation" in topic_lower or "bot" in topic_lower:
            return f"Automating {guild_topic} for content distribution"
        elif "ai" in topic_lower or "ml" in topic_lower:
            return f"Using AI to enhance {guild_topic}"
        else:
            return f"How {guild_topic} relates to content platform development"
    
    def create_crossover_article_brief(self, crossover: Dict) -> str:
        """Create a brief for a crossover article."""
        brief = f"""
# Crossover Opportunity: {crossover['guild_topic']}

**Relevance to Mangatrek**: {crossover['relevance_score']:.0f}/100

**Suggested Angle**: {crossover['crossover_angle']}

**Shared Keywords**: {', '.join(crossover['mangatrek_keywords'])}

## Potential Article Title
"{crossover['guild_topic']} Techniques for Content Platform Development"

## Why This Matters
Both Guild Radar and Mangatrek share core challenges around:
- Discovering and ranking emerging trends
- Automating content collection and distribution
- Building sustainable data pipelines
- Understanding user engagement patterns

This topic bridges both communities.
"""
        return brief
    
    def generate_crossover_plan(
        self,
        guild_topics: List[Dict],
        max_crossovers: int = 3
    ) -> Dict:
        """Generate a plan for cross-repo content collaboration."""
        crossovers = self.find_crossover_opportunities(guild_topics)[:max_crossovers]
        
        plan = {
            "generated_at": datetime.now().isoformat(),
            "total_opportunities": len(self.find_crossover_opportunities(guild_topics)),
            "recommended_crossovers": crossovers,
            "collaboration_ideas": [
                {
                    "title": "Shared Trend Detection Library",
                    "description": "Common code for finding trending topics both projects",
                    "effort": "medium"
                },
                {
                    "title": "Mutual Content Exchange",
                    "description": "Guild Radar shares AI trends; Mangatrek shares content trends",
                    "effort": "low"
                },
                {
                    "title": "Cross-Promotion Campaign",
                    "description": "Feature each other's discoveries in weekly briefs",
                    "effort": "low"
                }
            ]
        }
        
        return plan
    
    def export_analysis(self, guild_topics: List[Dict], filepath: str):
        """Export crossover analysis to JSON."""
        plan = self.generate_crossover_plan(guild_topics)
        
        with open(filepath, "w") as f:
            json.dump(plan, f, indent=2)
        
        return filepath


# Example usage
if __name__ == "__main__":
    comparator = MangatrekComparator()
    
    # Sample Guild topics
    sample_topics = [
        {"title": "Emerging LLM Trends in Content Creation", "score": 85},
        {"title": "Automated Web Scraping Best Practices", "score": 72},
        {"title": "Building Trending Topic Detection", "score": 78},
        {"title": "Data Pipeline Optimization Techniques", "score": 65},
    ]
    
    # Find crossovers
    crossovers = comparator.find_crossover_opportunities(sample_topics)
    
    print("Crossover Opportunities:")
    for co in crossovers:
        print(f"\n{co['guild_topic']} (Score: {co['relevance_score']:.0f})")
        print(f"  Angle: {co['crossover_angle']}")

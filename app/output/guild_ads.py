"""Rotating ads system for Guild Daily Brief newspaper."""
import json
import random
from datetime import datetime
from typing import List, Dict, Optional


class GuildAds:
    """Manage rotating funny Guild-themed ads."""
    
    def __init__(self):
        """Initialize with default ad library."""
        self.default_ads = [
            {
                "name": "Wand'Al Polishing",
                "tagline": "Des Libdil Demorating",
                "description": "Keep your wand (and code) polished! Professional enchantment services for every kind of staff.",
                "category": "magical_maintenance",
                "frequency": "common"
            },
            {
                "name": "Automated Owl Post",
                "tagline": "Your Messages Before You Send Them!",
                "description": "Revolutionary mail service. We deliver your owls before you even think of sending them. Quantum entanglement technology.",
                "category": "communication",
                "frequency": "common"
            },
            {
                "name": "Guild Catering - Butterbeer Batch",
                "tagline": "Fuel Your Build Sessions",
                "description": "Fresh butterbeer delivered to your dev cave. Now with 40% more debugging clarity. Not responsible for caffeination side effects.",
                "category": "sustenance",
                "frequency": "common"
            },
            {
                "name": "MystiCode™ IDE",
                "tagline": "Autocomplete Your Destiny",
                "description": "IDE with built-in prophecy module. It's not magic, it's machine learning. Probably.",
                "category": "dev_tools",
                "frequency": "common"
            },
            {
                "name": "Crystal Ball Analytics",
                "tagline": "Future-Proof Your Database",
                "description": "Know what your users want before they do. (Results may vary. Not responsible for temporal paradoxes.)",
                "category": "analytics",
                "frequency": "common"
            },
            {
                "name": "SpellCheck Pro",
                "tagline": "Catch Bugs Before They Exist",
                "description": "Time-traveling debugger. Find and fix errors in your codebase that haven't happened yet.",
                "category": "debugging",
                "frequency": "rare"
            },
            {
                "name": "Alchemy + AI Labs",
                "tagline": "We Turn Gold Into AI",
                "description": "Consulting for magical enterprises. Specializing in LLM alchemy and transformer transmutation.",
                "category": "consulting",
                "frequency": "rare"
            },
            {
                "name": "Guild Insurance Co",
                "tagline": "Coverage for Catastrophic Code",
                "description": "Protect yourself from production disasters. Plans start at 'hopefully it works' and go up to 'we have backups of our backups.'",
                "category": "insurance",
                "frequency": "rare"
            },
            {
                "name": "Enchanted GitHub",
                "tagline": "Version Control That Understands Magic",
                "description": "Git commits that write themselves. Merge conflicts resolve through ritual combat. Push to production with 100% confidence.",
                "category": "dev_tools",
                "frequency": "common"
            },
            {
                "name": "The Daily Brief - AI Craftspeople Edition",
                "tagline": "News That Predicts Reality",
                "description": "We report the news before it happens. Mystic journalism for the modern age.",
                "category": "media",
                "frequency": "rare"
            },
            {
                "name": "Floating Cauldron Cafe",
                "tagline": "Coffee That Literally Floats",
                "description": "Too busy coding to hold a cup? Our anti-gravity espresso does the work. Comes with a complementary levitation spell.",
                "category": "sustenance",
                "frequency": "common"
            },
            {
                "name": "Mystical Metrics",
                "tagline": "OKRs Aligned With The Stars",
                "description": "Quarterly objectives that actually align with cosmic forces. Better results guaranteed by astrological law.",
                "category": "management",
                "frequency": "rare"
            },
            {
                "name": "Lloyd's of Code",
                "tagline": "Insurance for Your DevOps",
                "description": "When your infrastructure catches fire (metaphorically or literally), we've got coverage. Established 2024. Never had a claim.",
                "category": "insurance",
                "frequency": "rare"
            },
            {
                "name": "Basilisk Testing Suite",
                "tagline": "Tests That Turn Bugs Into Stone",
                "description": "If your code makes direct eye contact with this test suite, it's dead. (Bugs, not code. Code is fine.)",
                "category": "testing",
                "frequency": "common"
            },
            {
                "name": "The Quill & the Algorithm",
                "tagline": "Content That Writes Itself",
                "description": "LLM-powered quill. Writes your blog posts, documentation, and existential crises.",
                "category": "content",
                "frequency": "common"
            }
        ]
        self.custom_ads = []
        self.ad_history = []
    
    def add_custom_ad(self, name: str, tagline: str, description: str, 
                     category: str = "custom", frequency: str = "common") -> Dict:
        """Add a custom ad to the rotation."""
        ad = {
            "name": name,
            "tagline": tagline,
            "description": description,
            "category": category,
            "frequency": frequency
        }
        self.custom_ads.append(ad)
        return ad
    
    def get_all_ads(self) -> List[Dict]:
        """Get all ads (default + custom)."""
        return self.default_ads + self.custom_ads
    
    def get_ads_by_frequency(self, frequency: str = "common") -> List[Dict]:
        """Get ads by frequency tier."""
        all_ads = self.get_all_ads()
        return [ad for ad in all_ads if ad.get("frequency") == frequency]
    
    def get_daily_ads(self, num_ads: int = 2, date: Optional[str] = None) -> List[Dict]:
        """
        Get deterministic daily ads based on date.
        Same date always returns same ads (but can shuffle seeds).
        """
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        # Use date as seed for reproducibility
        date_seed = sum(ord(c) for c in date)
        random.seed(date_seed)
        
        all_ads = self.get_all_ads()
        selected = random.sample(all_ads, min(num_ads, len(all_ads)))
        
        self.ad_history.append({
            "date": date,
            "ads": selected
        })
        
        return selected
    
    def format_ad_box(self, ad: Dict, style: str = "newspaper") -> str:
        """Format an ad as newspaper-style text box."""
        if style == "newspaper":
            lines = []
            lines.append("┌─" + "─" * 40 + "─┐")
            lines.append(f"│ {ad['name']:<40} │")
            lines.append(f"│ {ad['tagline']:<40} │")
            lines.append("├─" + "─" * 40 + "─┤")
            
            # Wrap description
            desc = ad['description']
            while len(desc) > 38:
                idx = 38
                while idx > 0 and desc[idx] != ' ':
                    idx -= 1
                lines.append(f"│ {desc[:idx]:<40} │")
                desc = desc[idx+1:]
            if desc:
                lines.append(f"│ {desc:<40} │")
            
            lines.append("└─" + "─" * 40 + "─┘")
            return "\n".join(lines)
        
        elif style == "html":
            html = f'''
<div style="border: 2px solid #2d1b00; padding: 12px; margin: 8px 0; 
            background-color: #f5e6d3; font-family: serif; max-width: 300px;">
    <div style="font-weight: bold; font-size: 14px; color: #2d1b00;">
        {ad['name']}
    </div>
    <div style="font-style: italic; font-size: 11px; color: #5c3d2e;">
        {ad['tagline']}
    </div>
    <div style="font-size: 12px; color: #2d1b00; margin-top: 8px; line-height: 1.4;">
        {ad['description']}
    </div>
</div>
'''
            return html
        
        elif style == "markdown":
            return f"""
**{ad['name']}**  
*{ad['tagline']}*

{ad['description']}
"""
        
        return str(ad)
    
    def format_ad_page(self, ads: List[Dict], style: str = "newspaper") -> str:
        """Format multiple ads as a page section."""
        lines = []
        
        if style == "newspaper":
            lines.append("\n" + "=" * 50)
            lines.append("CLASSIFIED ADVERTISEMENTS")
            lines.append("=" * 50 + "\n")
            
            for ad in ads:
                lines.append(self.format_ad_box(ad, style))
                lines.append("")
        
        elif style == "html":
            lines.append("<div style='width: 100%; margin-top: 20px;'>")
            lines.append("<h3 style='text-align: center; font-family: serif; color: #2d1b00;'>MYSTICAL MARKETPLACE</h3>")
            lines.append("<div style='display: flex; flex-wrap: wrap; justify-content: center;'>")
            
            for ad in ads:
                lines.append(self.format_ad_box(ad, style))
            
            lines.append("</div></div>")
        
        return "\n".join(lines)
    
    def export_ads(self, filepath: str):
        """Export all ads and history to JSON."""
        data = {
            "default_ads": self.default_ads,
            "custom_ads": self.custom_ads,
            "history": self.ad_history
        }
        
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
        
        return filepath


# Example usage
if __name__ == "__main__":
    ads = GuildAds()
    
    # Get today's ads
    daily = ads.get_daily_ads(2)
    print("Today's Featured Ads:")
    for ad in daily:
        print(ads.format_ad_box(ad))
        print()
    
    # Format multiple ads
    print(ads.format_ad_page(daily))

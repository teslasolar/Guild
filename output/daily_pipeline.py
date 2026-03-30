"""Orchestrate the daily brief generation and delivery pipeline."""
import os
import json
from datetime import datetime
from typing import Optional, List, Dict

# Handle imports whether called from root or from output directory
try:
    from output.newspaper_brief import NewspaperBriefGenerator
    from output.discord_extractor import DiscordConversationExtractor
    from output.mangatrek_comparator import MangatrekComparator
except ImportError:
    from newspaper_brief import NewspaperBriefGenerator
    from discord_extractor import DiscordConversationExtractor
    from mangatrek_comparator import MangatrekComparator


class DailyBriefPipeline:
    """End-to-end pipeline: extract → stories → compare → generate → deliver."""
    
    def __init__(self, config: Optional[Dict] = None):
        """Initialize pipeline with optional config."""
        self.config = config or self._load_config()
        self.generator = NewspaperBriefGenerator()
        self.extractor = DiscordConversationExtractor()
        self.comparator = MangatrekComparator()
        
        self.log = []
    
    def _load_config(self) -> Dict:
        """Load configuration from environment or file."""
        config = {
            "discord_bot_token": os.environ.get("DISCORD_BOT_TOKEN", ""),
            "discord_webhook_url": os.environ.get("DISCORD_WEBHOOK_URL", ""),
            "github_token": os.environ.get("GITHUB_TOKEN", ""),
            "num_stories": int(os.environ.get("BRIEF_NUM_STORIES", "5")),
            "num_ads": int(os.environ.get("BRIEF_NUM_ADS", "2")),
            "include_crossovers": os.environ.get("BRIEF_CROSSOVERS", "true").lower() == "true",
            "output_formats": ["markdown", "txt"],  # Both formats
        }
        
        return config
    
    def log_step(self, step: str, status: str, details: str = ""):
        """Log pipeline step."""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "step": step,
            "status": status,
            "details": details
        }
        self.log.append(entry)
        print(f"[{step}] {status}: {details}")
    
    def step_1_extract_discord_conversations(self) -> List[Dict]:
        """Step 1: Extract conversations from Discord."""
        self.log_step("EXTRACT_DISCORD", "starting", "Preparing to extract conversations")
        
        # TODO: Implement actual Discord API integration
        # For now, return sample data or saved conversation file
        
        # Check if there's a saved conversations file
        conv_file = "output/discord_conversations.json"
        if os.path.exists(conv_file):
            try:
                with open(conv_file, "r") as f:
                    data = json.load(f)
                    messages = data.get("recent_messages", [])
                    
                self.extractor.parse_conversation_data(messages)
                top_conversations = self.extractor.get_top_conversations(
                    self.config.get("num_stories", 5)
                )
                
                self.log_step("EXTRACT_DISCORD", "success", 
                            f"Extracted {len(top_conversations)} conversation threads")
                
                return top_conversations
            except Exception as e:
                self.log_step("EXTRACT_DISCORD", "warning", f"Error: {e}")
                return []
        else:
            self.log_step("EXTRACT_DISCORD", "skipped", "No Discord data (not integrated yet)")
            return []
    
    def step_2_fetch_radar_topics(self) -> List[Dict]:
        """Step 2: Fetch trending topics from Radar."""
        self.log_step("FETCH_TOPICS", "starting", "Loading radar topics")
        
        # Check for saved topics
        topics_file = "google_trends.json"  # Assuming this exists from radar runs
        
        try:
            if os.path.exists(topics_file):
                with open(topics_file, "r") as f:
                    data = json.load(f)
                    topics = data.get("trends", [])[:10]  # Top 10
                    
                self.log_step("FETCH_TOPICS", "success", 
                            f"Loaded {len(topics)} trending topics")
                
                return topics
        except Exception as e:
            self.log_step("FETCH_TOPICS", "warning", f"Error: {e}")
        
        # Fallback: return sample topics
        fallback_topics = [
            {
                "title": "Multimodal AI Models Gaining Traction",
                "score": 87,
                "source": "ArXiv",
                "url": "https://arxiv.org/recent"
            },
            {
                "title": "Prompt Engineering Best Practices",
                "score": 74,
                "source": "Reddit",
                "url": "https://reddit.com/r/MachineLearning"
            }
        ]
        
        self.log_step("FETCH_TOPICS", "fallback", "Using sample topics")
        return fallback_topics
    
    def step_3_generate_stories(self, 
                               conversations: List[Dict],
                               topics: List[Dict]) -> List[Dict]:
        """Step 3: Convert conversations into newspaper stories."""
        self.log_step("GENERATE_STORIES", "starting", 
                    f"Creating {len(conversations)} stories")
        
        if conversations:
            stories = self.generator.story_gen.create_stories_from_conversations(
                conversations,
                max_stories=self.config.get("num_stories", 5)
            )
        else:
            # Create stories from trending topics instead
            stories = []
            for i, topic in enumerate(topics[:self.config.get("num_stories", 5)]):
                story = self.generator.story_gen.create_story(
                    content=topic.get("title", ""),
                    story_type=["breakthrough", "discovery", "investigation"][i % 3],
                    tags=topic.get("tags", [])
                )
                stories.append(story)
        
        self.log_step("GENERATE_STORIES", "success", f"Generated {len(stories)} stories")
        return stories
    
    def step_4_find_crossovers(self, topics: List[Dict]) -> List[Dict]:
        """Step 4: Find Mangatrek crossover opportunities."""
        self.log_step("FIND_CROSSOVERS", "starting", "Analyzing Mangatrek connections")
        
        if not self.config.get("include_crossovers"):
            self.log_step("FIND_CROSSOVERS", "skipped", "Crossovers disabled in config")
            return []
        
        try:
            # Set GitHub token if available
            if self.config.get("github_token"):
                self.comparator.set_github_token(self.config["github_token"])
            
            crossovers = self.comparator.find_crossover_opportunities(
                topics,
                max_topics=3
            )
            
            self.log_step("FIND_CROSSOVERS", "success", 
                        f"Found {len(crossovers)} crossover opportunities")
            
            return crossovers
        except Exception as e:
            self.log_step("FIND_CROSSOVERS", "error", str(e))
            return []
    
    def step_5_generate_brief(self,
                             stories: List[Dict],
                             topics: List[Dict],
                             crossovers: List[Dict]) -> Dict:
        """Step 5: Generate complete newspaper brief."""
        self.log_step("GENERATE_BRIEF", "starting", "Creating newspaper brief")
        
        try:
            # Get daily ads
            daily_ads = self.generator.ads.get_daily_ads(
                self.config.get("num_ads", 2)
            )
            
            # Generate both formats
            brief_txt = self.generator.create_full_brief(
                stories=stories,
                topics=topics,
                crossovers=crossovers,
                daily_ads=daily_ads,
                include_ads=True
            )
            
            brief_md = self.generator.create_markdown_brief(
                stories=stories,
                topics=topics,
                crossovers=crossovers
            )
            
            self.log_step("GENERATE_BRIEF", "success", "Brief created in both formats")
            
            return {
                "text": brief_txt,
                "markdown": brief_md,
                "stories": len(stories),
                "topics": len(topics),
                "crossovers": len(crossovers),
                "ads": len(daily_ads)
            }
        except Exception as e:
            self.log_step("GENERATE_BRIEF", "error", str(e))
            raise
    
    def step_6_save_brief(self, brief_data: Dict) -> Dict:
        """Step 6: Save brief to files."""
        self.log_step("SAVE_BRIEF", "starting", "Writing to files")
        
        try:
            files = {}
            
            # Save text version
            txt_file = self.generator.save_brief(
                brief_data["text"],
                format_type="txt"
            )
            files["text"] = txt_file
            
            # Save markdown version
            md_file = self.generator.save_brief(
                brief_data["markdown"],
                format_type="md"
            )
            files["markdown"] = md_file
            
            self.log_step("SAVE_BRIEF", "success", f"Saved to: {txt_file}, {md_file}")
            
            return files
        except Exception as e:
            self.log_step("SAVE_BRIEF", "error", str(e))
            raise
    
    def step_7_post_to_discord(self, brief_data: Dict) -> bool:
        """Step 7: Post brief to Discord."""
        self.log_step("POST_DISCORD", "starting", "Preparing Discord post")
        
        webhook_url = self.config.get("discord_webhook_url")
        if not webhook_url:
            self.log_step("POST_DISCORD", "skipped", "No webhook URL configured")
            return False
        
        try:
            import requests
            
            # Use markdown version for Discord (better formatted)
            markdown_brief = brief_data["markdown"]
            
            # Check Discord 2000 char limit
            if len(markdown_brief) > 1900:
                # Split into chunks
                chunks = self._split_for_discord(markdown_brief)
            else:
                chunks = [markdown_brief]
            
            for i, chunk in enumerate(chunks):
                payload = {"content": chunk}
                response = requests.post(webhook_url, json=payload)
                response.raise_for_status()
                
                # Small delay between posts
                import time
                time.sleep(0.5)
            
            self.log_step("POST_DISCORD", "success", 
                        f"Posted {len(chunks)} message(s) to Discord")
            
            return True
        except Exception as e:
            self.log_step("POST_DISCORD", "error", str(e))
            return False
    
    def _split_for_discord(self, text: str, max_length: int = 1900) -> List[str]:
        """Split text into Discord-safe chunks."""
        chunks = []
        current = ""
        
        for line in text.split("\n"):
            if len(current) + len(line) + 1 > max_length:
                chunks.append(current)
                current = line + "\n"
            else:
                current += line + "\n"
        
        if current:
            chunks.append(current)
        
        return chunks
    
    def run_full_pipeline(self) -> Dict:
        """Execute complete daily brief pipeline."""
        print("\n" + "="*80)
        print("🔮 DAILY BRIEF GENERATION PIPELINE STARTED")
        print("="*80 + "\n")
        
        try:
            # Step 1: Extract Discord
            conversations = self.step_1_extract_discord_conversations()
            
            # Step 2: Fetch topics
            topics = self.step_2_fetch_radar_topics()
            
            # Step 3: Generate stories
            stories = self.step_3_generate_stories(conversations, topics)
            
            # Step 4: Find crossovers
            crossovers = self.step_4_find_crossovers(topics)
            
            # Step 5: Generate brief
            brief_data = self.step_5_generate_brief(stories, topics, crossovers)
            
            # Step 6: Save to files
            files = self.step_6_save_brief(brief_data)
            
            # Step 7: Post to Discord
            discord_success = self.step_7_post_to_discord(brief_data)
            
            result = {
                "status": "success",
                "timestamp": datetime.now().isoformat(),
                "files": files,
                "discord_posted": discord_success,
                "stats": {
                    "stories": brief_data["stories"],
                    "topics": brief_data["topics"],
                    "crossovers": brief_data["crossovers"],
                    "ads": brief_data["ads"]
                },
                "log": self.log
            }
            
            self.log_step("PIPELINE", "complete", "Daily brief generation successful!")
            
            return result
        
        except Exception as e:
            self.log_step("PIPELINE", "error", str(e))
            return {
                "status": "error",
                "error": str(e),
                "log": self.log
            }


# CLI entry point
if __name__ == "__main__":
    import sys
    
    pipeline = DailyBriefPipeline()
    result = pipeline.run_full_pipeline()
    
    print("\n" + "="*80)
    print("PIPELINE RESULTS")
    print("="*80)
    print(json.dumps(result, indent=2))
    
    if result["status"] != "success":
        sys.exit(1)

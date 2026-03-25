# Local Model Generator for Guild Radar
# Uses transformers with local models for mystical content generation

from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import json
from datetime import datetime
import asyncio

class LocalModelGenerator:
    def __init__(self, model_name="microsoft/DialoGPT-medium"):
        """Initialize local model for mystical content generation"""
        self.model_name = model_name
        self.generator = None
        self.tokenizer = None
        self.load_model()
    
    def load_model(self):
        """Load the local model"""
        try:
            print(f"🔮 Loading mystical model: {self.model_name}")
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForCausalLM.from_pretrained(self.model_name)
            self.generator = pipeline("text-generation", model=self.model, tokenizer=self.tokenizer)
            print("✨ Mystical model loaded successfully!")
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            # Fallback to a simpler approach
            self.generator = None
    
    async def generate_mystical_content(self, trend_data):
        """Generate mystical content using local model"""
        
        if not self.generator:
            return self._generate_fallback_content(trend_data)
        
        prompt = f"""
        You are the mystical content generator for the AI Craftspeople Guild.
        Create Hogwarts-style magical content for this AI trend:
        
        TREND: {trend_data.get('title', 'Unknown')}
        VOLUME: {trend_data.get('volume', 0)} searches
        GROWTH: {trend_data.get('growth_rate', 0)}%
        SIGNATURE: {trend_data.get('magical_signature', '🔮 Unknown energies')}
        
        Generate mystical content in JSON format:
        {{
            "headline": "Catchy mystical headline",
            "lead_paragraph": "Main mystical analysis",
            "technical_insight": "Practical AI perspective", 
            "guild_recommendation": "What craftspeople should do",
            "mystical_prediction": "Future magical trajectory",
            "call_to_action": "What readers should do next"
        }}
        """
        
        try:
            # Generate content
            result = self.generator(prompt, max_length=500, num_return_sequences=1, temperature=0.8)
            content_text = result[0]['generated_text']
            
            # Try to parse JSON
            try:
                content = json.loads(content_text.split('}')[-2] + '}')
            except:
                content = self._parse_fallback_content(content_text, trend_data)
            
            return content
            
        except Exception as e:
            print(f"❌ Content generation failed: {e}")
            return self._generate_fallback_content(trend_data)
    
    def _generate_fallback_content(self, trend_data):
        """Generate fallback mystical content"""
        return {
            'headline': f"✨ {trend_data.get('title', 'Mystical Pattern Detected')} ✨",
            'lead_paragraph': f"The Guild's crystal balls detect rising magical energy around {trend_data.get('title', 'this pattern')}. {trend_data.get('magical_signature', '🔮 Unknown energies detected')}",
            'technical_insight': f"With {trend_data.get('volume', 0):,} searches and {trend_data.get('growth_rate', 0)}% growth, this pattern warrants attention.",
            'guild_recommendation': "AI craftspeople should prepare content and tools addressing this emerging trend.",
            'mystical_prediction': trend_data.get('prediction', '🔮 Monitoring...'),
            'call_to_action': "Monitor the Guild Radar for updates on this mystical pattern."
        }
    
    def _parse_fallback_content(self, content_text, trend_data):
        """Parse content from generated text"""
        return {
            'headline': f"✨ {trend_data.get('title', 'Mystical Pattern')} ✨",
            'lead_paragraph': content_text[:200] + "...",
            'technical_insight': "Mystical energies align with emerging AI patterns.",
            'guild_recommendation': "Craftspeople should monitor these magical signals.",
            'mystical_prediction': trend_data.get('prediction', '🔮 Monitoring...'),
            'call_to_action': "Join the Guild Council to discuss further."
        }

if __name__ == "__main__":
    # Test the local model
    generator = LocalModelGenerator()
    
    sample_trend = {
        'title': '✨ AI Crystal Ball Technology ✨',
        'volume': 15000,
        'growth_rate': 75,
        'magical_signature': '🔮 Crystal ball shows rising energy',
        'prediction': '🚀 Ascending to stratosphere'
    }
    
    async def test():
        content = await generator.generate_mystical_content(sample_trend)
        print("✨ Generated mystical content:")
        print(json.dumps(content, indent=2))
    
    asyncio.run(test())

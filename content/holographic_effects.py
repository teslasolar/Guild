import os
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from datetime import datetime
import json
import random

# Optional webllm import
try:
    import webllm
    WEBLLM_AVAILABLE = True
except ImportError:
    WEBLLM_AVAILABLE = False
    print("⚠️ webllm not available, using fallback holographic effects")

class HolographicEffectGenerator:
    def __init__(self, model_name="Phi-3-mini-4k-instruct"):
        self.client = webllm if WEBLLM_AVAILABLE else None
        self.model_name = model_name
        self.magical_colors = [
            (139, 69, 19),    # Hogwarts brown
            (25, 25, 112),    # Deep blue
            (255, 215, 0),    # Gold
            (128, 0, 128),    # Purple
            (0, 255, 255),    # Cyan
        ]
        
    def generate_holographic_overlay(self, trend_data, base_image_path=None):
        """Generate mystical holographic overlay for trend visualization"""
        
        # Create base canvas or load existing image
        if base_image_path and os.path.exists(base_image_path):
            base_image = Image.open(base_image_path)
            base_image = base_image.resize((512, 512))
        else:
            base_image = self._create_crystal_ball_background()
        
        # Apply holographic effects with topic-specific variations
        holographic_image = self._apply_holographic_effects(base_image, trend_data)
        
        # Add mystical symbols and text
        final_image = self._add_mystical_elements(holographic_image, trend_data)
        
        return final_image
    
    def _create_crystal_ball_background(self):
        """Create mystical crystal ball background with vibrant colors"""
        img = Image.new('RGB', (512, 512), (10, 5, 20))  # Darker base
        draw = ImageDraw.Draw(img)
        
        # Create multiple layered gradient circles with different colors
        colors = [
            (255, 100, 150),  # Pink
            (100, 200, 255),  # Blue
            (255, 200, 100),  # Gold
            (150, 255, 150),  # Green
            (255, 150, 255),  # Magenta
        ]
        
        for layer, color in enumerate(colors):
            radius = 200 - layer * 30
            if radius > 0:
                for i in range(radius, 0, -3):
                    alpha = int(255 * (i / radius) * 0.7)  # More opacity
                    blended_color = (
                        min(255, int(color[0] * (i / radius) + 20)),
                        min(255, int(color[1] * (i / radius) + 20)),
                        min(255, int(color[2] * (i / radius) + 30))
                    )
                    draw.ellipse([256-i, 256-i, 256+i, 256+i], fill=blended_color)
        
        # Add some mystical sparkles
        for _ in range(50):
            x = random.randint(100, 412)
            y = random.randint(100, 412)
            size = random.randint(1, 3)
            sparkle_color = random.choice(colors)
            draw.ellipse([x-size, y-size, x+size, y+size], fill=sparkle_color)
        
        return img
    
    def _apply_holographic_effects(self, base_image, trend_data):
        """Apply holographic shimmer and transparency effects with topic-specific variations"""
        
        # Create holographic shimmer layer
        shimmer = Image.new('RGBA', base_image.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(shimmer)
        
        # Generate topic-specific seed for variation
        title = trend_data.get('title', '')
        source = trend_data.get('source', '')
        score = trend_data.get('score', 0)
        seed = hash(title + source + str(score)) % 1000
        random.seed(seed)
        
        # Generate mystical patterns based on trend velocity and topic data
        velocity = trend_data.get('growth_rate', 0)
        pattern_count = int(15 + velocity / 5) + (seed % 10)  # More patterns
        
        # Choose a dominant color scheme based on topic
        color_schemes = [
            [(255, 100, 150), (100, 200, 255), (255, 200, 100)],  # Bright
            [(255, 150, 50), (50, 255, 150), (150, 50, 255)],     # Vibrant
            [(255, 255, 100), (100, 255, 255), (255, 100, 255)], # Electric
            [(255, 150, 255), (150, 255, 150), (150, 150, 255)], # Pastel
        ]
        color_scheme = color_schemes[seed % len(color_schemes)]
        
        for i in range(pattern_count):
            # Create mystical symbols with topic-based positioning
            x = random.randint(30, 482)
            y = random.randint(30, 482)
            size = random.randint(15, 60) + (seed % 30)  # Larger sizes
            
            # Holographic color with higher opacity
            color_index = (seed + i) % len(color_scheme)
            color = (*color_scheme[color_index], 180)  # More opaque
            
            # Draw mystical shapes, varied by topic
            shape_types = ['star', 'moon', 'crystal', 'lightning', 'orb', 'rune']
            shape_type = shape_types[(seed + i) % len(shape_types)]
            
            if shape_type == 'star':
                self._draw_star(draw, x, y, size, color)
            elif shape_type == 'moon':
                self._draw_moon(draw, x, y, size, color)
            elif shape_type == 'crystal':
                self._draw_crystal(draw, x, y, size, color)
            elif shape_type == 'orb':
                self._draw_orb(draw, x, y, size, color)
            elif shape_type == 'rune':
                self._draw_rune(draw, x, y, size, color)
            else:
                self._draw_lightning(draw, x, y, size, color)
        
        # Apply shimmer overlay
        result = Image.alpha_composite(base_image.convert('RGBA'), shimmer)
        return result
    
    def _add_mystical_elements(self, image, trend_data):
        """Add mystical text and symbols to the holographic image"""
        draw = ImageDraw.Draw(image)
        
        # Add trend title with mystical font effect
        title = trend_data.get('title', 'Mystical Pattern Detected')
        title = title[:30] + '...' if len(title) > 30 else title
        
        # Create mystical text effect
        for offset in range(3, 0, -1):
            color = (
                min(255, 255 - offset * 50),
                min(255, 215 - offset * 30),
                min(255, 0 + offset * 50)
            )
            draw.text((52 - offset, 52 - offset), title, fill=color)
        
        # Add magical signature
        signature = trend_data.get('magical_signature', '🔮 Crystal ball shows rising energy')
        draw.text((52, 450), signature, fill=(255, 215, 0))
        
        # Add mystical borders
        self._draw_magical_border(draw, image.size)
        
        return image
    
    def _draw_star(self, draw, x, y, size, color):
        """Draw mystical star shape"""
        points = []
        for i in range(10):
            angle = np.pi * i / 5
            if i % 2 == 0:
                r = size
            else:
                r = size // 2
            px = x + r * np.cos(angle - np.pi / 2)
            py = y + r * np.sin(angle - np.pi / 2)
            points.append((px, py))
        draw.polygon(points, fill=color)
    
    def _draw_moon(self, draw, x, y, size, color):
        """Draw mystical moon shape"""
        draw.ellipse([x - size, y - size, x + size, y + size], fill=color)
        draw.ellipse([x - size//2, y - size, x + size, y + size], fill=(20, 20, 40))
    
    def _draw_crystal(self, draw, x, y, size, color):
        """Draw mystical crystal shape"""
        points = [
            (x, y - size),
            (x + size//2, y - size//2),
            (x + size//2, y + size//2),
            (x, y + size),
            (x - size//2, y + size//2),
            (x - size//2, y - size//2)
        ]
        draw.polygon(points, fill=color)
    
    def _draw_lightning(self, draw, x, y, size, color):
        """Draw mystical lightning bolt"""
        points = [
            (x, y - size),
            (x + size//3, y - size//3),
            (x - size//6, y),
            (x + size//2, y + size)
        ]
        for i in range(len(points) - 1):
            draw.line([points[i], points[i + 1]], fill=color, width=3)
    
    def _draw_orb(self, draw, x, y, size, color):
        """Draw mystical energy orb"""
        # Outer glow
        for i in range(3):
            alpha_color = (*color[:3], max(50, color[3] - i * 30))
            draw.ellipse([x - size - i*2, y - size - i*2, x + size + i*2, y + size + i*2], fill=alpha_color)
        
        # Inner core
        core_color = (*color[:3], 255)
        draw.ellipse([x - size//3, y - size//3, x + size//3, y + size//3], fill=core_color)
    
    def _draw_rune(self, draw, x, y, size, color):
        """Draw mystical rune symbol"""
        # Draw a simple rune-like symbol
        rune_points = [
            (x, y - size//2),      # Top
            (x + size//3, y),      # Right top
            (x, y + size//2),      # Bottom
            (x - size//3, y),      # Left top
        ]
        draw.polygon(rune_points, fill=color)
        
        # Add center dot
        draw.ellipse([x-2, y-2, x+2, y+2], fill=(*color[:3], 255))
    
    def _draw_magical_border(self, draw, size):
        """Draw mystical border with symbols"""
        border_color = (139, 69, 19)
        
        # Draw main border
        draw.rectangle([10, 10, size[0] - 10, size[1] - 10], outline=border_color, width=3)
        
        # Add mystical symbols at corners
        symbols = ['🔮', '✨', '🌟', '🦉']
        positions = [(20, 20), (size[0] - 40, 20), (20, size[1] - 40), (size[0] - 40, size[1] - 40)]
        
        for symbol, pos in zip(symbols, positions):
            # Note: PIL doesn't support emoji rendering directly
            # In production, use a font that supports emojis or draw shapes
            draw.text(pos, symbol[:1], fill=(255, 215, 0))
    
    def create_animated_holographic_gif(self, trend_data, output_path, base_image_path=None):
        """Create animated holographic GIF from trend data"""
        
        frames = []
        
        # Generate multiple frames with different effects
        for frame in range(12):  # 12 frames for smooth animation
            # Create base image or load from path
            if base_image_path and os.path.exists(base_image_path) and frame == 0:
                base_image = Image.open(base_image_path)
                base_image = base_image.resize((512, 512))
            else:
                base_image = self._create_crystal_ball_background()
            
            # Apply frame-specific effects
            holographic_image = self._apply_holographic_effects(base_image, trend_data)
            
            # Add mystical elements
            final_image = self._add_mystical_elements(holographic_image, trend_data)
            
            # Add frame-specific animation effect
            animated_image = self._add_frame_animation(final_image, frame)
            
            frames.append(animated_image)
        
        # Save as animated GIF
        frames[0].save(
            output_path,
            save_all=True,
            append_images=frames[1:],
            duration=100,  # 100ms per frame
            loop=0
        )
        
        print(f"✨ Created animated holographic GIF: {output_path}")
    
    def _add_frame_animation(self, image, frame_number):
        """Add frame-specific animation effects"""
        # Create shimmer effect that changes with frame
        shimmer_layer = Image.new('RGBA', image.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(shimmer_layer)
        
        # Animated shimmer position
        shimmer_x = 50 + (frame_number * 30) % 400
        shimmer_y = 50 + (frame_number * 20) % 400
        
        # Draw shimmer effect
        for i in range(5):
            alpha = 100 - i * 20
            size = 20 + i * 10
            color = (*random.choice(self.magical_colors), alpha)
            draw.ellipse([shimmer_x - size, shimmer_y - size, shimmer_x + size, shimmer_y + size], fill=color)
        
        # Combine with base image
        result = Image.alpha_composite(image.convert('RGBA'), shimmer_layer)
        return result
    
    def generate_trend_report_image(self, trend_data_list, output_path):
        """Generate comprehensive trend report image with holographic effects"""
        
        # Create large canvas for multiple trends
        img = Image.new('RGB', (1024, 1024), (20, 20, 40))
        draw = ImageDraw.Draw(img)
        
        # Add title
        draw.text((50, 30), "✨ Guild Radar Mystical Report ✨", fill=(255, 215, 0))
        draw.text((50, 60), f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", fill=(255, 255, 255))
        
        # Add top 5 trends with holographic effects
        y_offset = 100
        for i, trend in enumerate(trend_data_list[:5]):
            # Create mini holographic visualization for each trend
            mini_img = self.generate_holographic_overlay(trend)
            mini_img = mini_img.resize((150, 150))
            
            # Paste into main image
            img.paste(mini_img, (50, y_offset))
            
            # Add trend information
            title = trend.get('title', 'Unknown')[:40]
            draw.text((220, y_offset + 20), title, fill=(255, 215, 0))
            draw.text((220, y_offset + 40), trend.get('magical_signature', ''), fill=(255, 255, 255))
            draw.text((220, y_offset + 60), f"Volume: {trend.get('volume', 0):,}", fill=(200, 200, 200))
            
            y_offset += 180
        
        # Add magical border
        self._draw_magical_border(draw, img.size)
        
        # Save final report
        img.save(output_path)
        print(f"📰 Generated mystical trend report: {output_path}")

if __name__ == "__main__":
    # Example usage
    generator = HolographicEffectGenerator("Phi-3-mini-4k-instruct")
    
    sample_trend = {
        'title': '✨ AI Crystal Ball Technology ✨',
        'volume': 15000,
        'growth_rate': 75,
        'magical_signature': '🔮 Crystal ball shows rising energy',
        'prediction': '🚀 Ascending to stratosphere'
    }
    
    # Generate static holographic image
    holographic_img = generator.generate_holographic_overlay(sample_trend)
    holographic_img.save('output/holographic_sample.png')
    
    # Generate animated GIF
    generator.create_animated_holographic_gif(sample_trend, 'output/holographic_sample.gif')
    
    print("✨ Holographic effects generation complete!")

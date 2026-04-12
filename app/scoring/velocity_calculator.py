# Velocity Calculator for Guild Radar
# Calculates trend velocity and growth potential across platforms

import json
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Any

class VelocityCalculator:
    def __init__(self):
        self.time_windows = {
            'hourly': 1,
            'daily': 24,
            'weekly': 168
        }
        
        # Velocity thresholds for mystical classification
        self.velocity_thresholds = {
            'explosive': 100,    # >100% growth
            'rapid': 50,        # 50-100% growth
            'moderate': 20,     # 20-50% growth
            'slow': 5,          # 5-20% growth
            'dormant': 0        # <5% growth
        }
    
    def calculate_trend_velocity(self, current_data: List[Dict], historical_data: List[Dict] = None) -> Dict:
        """Calculate velocity for trends across all platforms"""
        
        velocity_results = {}
        
        for trend in current_data:
            trend_id = self._generate_trend_id(trend)
            
            # Calculate platform-specific velocity
            platform_velocity = self._calculate_platform_velocity(trend, historical_data)
            
            # Calculate cross-platform velocity
            cross_platform_velocity = self._calculate_cross_platform_velocity(trend, current_data)
            
            # Determine mystical trajectory
            trajectory = self._determine_trajectory(platform_velocity, cross_platform_velocity)
            
            velocity_results[trend_id] = {
                'trend': trend,
                'platform_velocity': platform_velocity,
                'cross_platform_velocity': cross_platform_velocity,
                'trajectory': trajectory,
                'magical_signature': self._generate_magical_signature(trajectory),
                'urgency_score': self._calculate_urgency(platform_velocity, cross_platform_velocity),
                'timestamp': datetime.now().isoformat()
            }
        
        return velocity_results
    
    def _generate_trend_id(self, trend: Dict) -> str:
        """Generate unique ID for trend"""
        title = trend.get('title', '').lower()
        # Remove mystical symbols and normalize
        import re
        normalized = re.sub(r'[^\w\s]', '', title)
        return normalized.replace(' ', '_')[:50]
    
    def _calculate_platform_velocity(self, trend: Dict, historical_data: List[Dict] = None) -> Dict:
        """Calculate velocity for a specific platform"""
        
        platform = trend.get('platform', 'unknown')
        current_volume = trend.get('volume', trend.get('score', 0))
        growth_rate = trend.get('growth_rate', 0)
        
        # If we have historical data, calculate actual velocity
        if historical_data:
            historical_trend = self._find_historical_trend(trend, historical_data)
            if historical_trend:
                historical_volume = historical_trend.get('volume', historical_trend.get('score', 0))
                
                if historical_volume > 0:
                    actual_growth_rate = ((current_volume - historical_volume) / historical_volume) * 100
                    growth_rate = actual_growth_rate
        
        # Calculate velocity score
        velocity_score = self._calculate_velocity_score(current_volume, growth_rate)
        
        return {
            'platform': platform,
            'current_volume': current_volume,
            'growth_rate': growth_rate,
            'velocity_score': velocity_score,
            'velocity_class': self._classify_velocity(growth_rate)
        }
    
    def _calculate_cross_platform_velocity(self, trend: Dict, all_trends: List[Dict]) -> Dict:
        """Calculate velocity across multiple platforms"""
        
        trend_title_normalized = self._normalize_title(trend.get('title', ''))
        
        # Find similar trends across platforms
        similar_trends = []
        for other_trend in all_trends:
            if other_trend.get('title') != trend.get('title'):
                other_title_normalized = self._normalize_title(other_trend.get('title', ''))
                
                # Calculate similarity
                similarity = self._calculate_title_similarity(trend_title_normalized, other_title_normalized)
                if similarity > 0.7:  # 70% similarity threshold
                    similar_trends.append(other_trend)
        
        # Calculate cross-platform metrics
        platform_count = len(set(t.get('platform') for t in similar_trends)) + 1  # +1 for current trend
        total_volume = sum(t.get('volume', t.get('score', 0)) for t in similar_trends) + trend.get('volume', trend.get('score', 0))
        avg_growth_rate = np.mean([t.get('growth_rate', 0) for t in similar_trends] + [trend.get('growth_rate', 0)])
        
        return {
            'platform_count': platform_count,
            'total_volume': total_volume,
            'avg_growth_rate': avg_growth_rate,
            'cross_platform_score': platform_count * avg_growth_rate,
            'similar_trends': len(similar_trends)
        }
    
    def _determine_trajectory(self, platform_velocity: Dict, cross_platform_velocity: Dict) -> str:
        """Determine mystical trajectory based on velocity metrics"""
        
        platform_score = platform_velocity['velocity_score']
        cross_platform_score = cross_platform_velocity['cross_platform_score']
        platform_count = cross_platform_velocity['platform_count']
        
        # Combined trajectory calculation
        combined_score = platform_score + (cross_platform_score * 0.3) + (platform_count * 10)
        
        if combined_score > 200 and platform_count > 2:
            return "🚀 Ascending to stratosphere - IMMEDIATE ATTENTION"
        elif combined_score > 100 and platform_count > 1:
            return "📈 Rising rapidly - CONTENT NEEDED"
        elif combined_score > 50:
            return "🌟 Awakening pattern - MONITOR CLOSELY"
        elif combined_score > 20:
            return "🔮 Magical energies gathering - EARLY STAGE"
        else:
            return "📜 Dormant magical energy - PATIENT OBSERVATION"
    
    def _generate_magical_signature(self, trajectory: str) -> str:
        """Generate mystical signature based on trajectory"""
        
        signatures = {
            "🚀 Ascending to stratosphere - IMMEDIATE ATTENTION": "⚡ Lightning bolt of innovation detected",
            "📈 Rising rapidly - CONTENT NEEDED": "🔮 Crystal ball shows rising energy",
            "🌟 Awakening pattern - MONITOR CLOSELY": "🌟 Star pattern alignment confirmed",
            "🔮 Magical energies gathering - EARLY STAGE": "📜 Ancient scrolls mention similar patterns",
            "📜 Dormant magical energy - PATIENT OBSERVATION": "🦉 Owl wisdom validates this trend"
        }
        
        return signatures.get(trajectory, "✨ Mystical convergence detected")
    
    def _calculate_urgency(self, platform_velocity: Dict, cross_platform_velocity: Dict) -> int:
        """Calculate urgency score (0-100)"""
        
        base_urgency = platform_velocity['velocity_score']
        cross_platform_bonus = cross_platform_velocity['platform_count'] * 10
        volume_bonus = min(cross_platform_velocity['total_volume'] / 1000, 20)
        
        urgency = base_urgency + cross_platform_bonus + volume_bonus
        return min(int(urgency), 100)
    
    def _calculate_velocity_score(self, volume: int, growth_rate: float) -> float:
        """Calculate velocity score based on volume and growth"""
        
        # Volume score (logarithmic scale)
        volume_score = np.log10(max(volume, 1)) * 10
        
        # Growth rate score
        growth_score = growth_rate
        
        # Combined score
        return volume_score + growth_score
    
    def _classify_velocity(self, growth_rate: float) -> str:
        """Classify velocity into mystical categories"""
        
        if growth_rate >= self.velocity_thresholds['explosive']:
            return "explosive"
        elif growth_rate >= self.velocity_thresholds['rapid']:
            return "rapid"
        elif growth_rate >= self.velocity_thresholds['moderate']:
            return "moderate"
        elif growth_rate >= self.velocity_thresholds['slow']:
            return "slow"
        else:
            return "dormant"
    
    def _normalize_title(self, title: str) -> str:
        """Normalize title for comparison"""
        import re
        # Remove mystical symbols and convert to lowercase
        normalized = re.sub(r'[^\w\s]', '', title.lower())
        return normalized.strip()
    
    def _calculate_title_similarity(self, title1: str, title2: str) -> float:
        """Calculate similarity between two titles"""
        
        # Simple word overlap similarity
        words1 = set(title1.split())
        words2 = set(title2.split())
        
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        if not union:
            return 0.0
        
        return len(intersection) / len(union)
    
    def _find_historical_trend(self, current_trend: Dict, historical_data: List[Dict]) -> Dict:
        """Find corresponding historical trend"""
        
        current_title_normalized = self._normalize_title(current_trend.get('title', ''))
        
        for historical_trend in historical_data:
            historical_title_normalized = self._normalize_title(historical_trend.get('title', ''))
            
            similarity = self._calculate_title_similarity(current_title_normalized, historical_title_normalized)
            if similarity > 0.8:  # 80% similarity threshold
                return historical_trend
        
        return None
    
    def save_velocity_results(self, velocity_results: Dict, filename: str = 'velocity_scores.json'):
        """Save velocity calculation results"""
        
        output = {
            'calculation_time': datetime.now().isoformat(),
            'total_trends': len(velocity_results),
            'velocity_results': velocity_results
        }
        
        with open(filename, 'w') as f:
            json.dump(output, f, indent=2)
        
        print(f"📊 Saved velocity results to {filename}")
    
    def get_top_velocity_trends(self, velocity_results: Dict, limit: int = 10) -> List[Dict]:
        """Get top trends by velocity score"""
        
        # Sort by urgency score
        sorted_trends = sorted(
            velocity_results.values(),
            key=lambda x: x['urgency_score'],
            reverse=True
        )
        
        return sorted_trends[:limit]

if __name__ == "__main__":
    # Example usage
    calculator = VelocityCalculator()
    
    # Sample data
    current_trends = [
        {
            'title': '✨ AI Crystal Ball Technology ✨',
            'volume': 15000,
            'growth_rate': 75,
            'platform': 'google_trends'
        },
        {
            'title': '✨ Mystical Neural Networks ✨',
            'volume': 8000,
            'growth_rate': 45,
            'platform': 'reddit'
        }
    ]
    
    velocity_results = calculator.calculate_trend_velocity(current_trends)
    calculator.save_velocity_results(velocity_results)
    
    top_trends = calculator.get_top_velocity_trends(velocity_results)
    print(f"🚀 Top velocity trends: {len(top_trends)}")
    
    for trend in top_trends[:3]:
        print(f"🔮 {trend['trend']['title']}: {trend['trajectory']}")

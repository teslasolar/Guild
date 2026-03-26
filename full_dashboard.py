"""Full Guild Radar Dashboard - The Daily Prophet Mystical Edition."""
from flask import Flask, jsonify, render_template_string
import radar
import json
from datetime import datetime
from collections import defaultdict

app = Flask(__name__)

# Global cache for topics
cached_topics = []
last_scan = None

def calculate_score_components(topic):
    """Extract score components from a topic."""
    from config import WEIGHTS, GUILD_EXPERTISE, AI_KEYWORDS
    
    title_lower = topic["title"].lower()
    
    # Velocity: how fast it's rising
    velocity = topic.get("engagement", 0) / max(topic.get("age_hours", 1), 0.1)
    velocity_norm = min(velocity / 100, 1)
    
    # Freshness: recency bonus
    freshness = max(0, 24 - topic.get("age_hours", 0)) / 24
    
    # Relevance: how well it matches guild expertise
    relevance_score = 0
    for expertise in GUILD_EXPERTISE:
        if expertise in title_lower:
            relevance_score += 1
    relevance = min(relevance_score / 3, 1)
    
    # Volume: raw engagement score
    volume = min(topic.get("score_raw", 0) / 1000, 1)
    
    # Competition: if it's a breakout, lower competition score
    competition = 0.5 if topic.get("is_breakout", False) else 1
    
    return {
        "velocity": round(velocity_norm * WEIGHTS["velocity"] * 100, 1),
        "freshness": round(freshness * WEIGHTS["freshness"] * 100, 1),
        "relevance": round(relevance * WEIGHTS["relevance"] * 100, 1),
        "volume": round(volume * WEIGHTS["volume"] * 100, 1),
        "competition": round(competition * WEIGHTS["competition"] * 100, 1),
    }

@app.route('/')
def dashboard():
    global cached_topics, last_scan
    
    # Run scan if not done recently
    if not last_scan or (datetime.now() - last_scan).seconds > 3600:  # 1 hour cache
        try:
            cached_topics = radar.run_radar()
            last_scan = datetime.now()
        except Exception as e:
            return f"Error running radar: {e}"
    
    # Take top 20 topics total
    top_topics = cached_topics[:20]

    # Group topics by source for stats display
    topics_by_source = defaultdict(list)
    for topic in top_topics:
        source = topic.get('source', 'unknown')
        topics_by_source[source].append(topic)

    # Generate HTML with Hogwarts newspaper styling
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>✨ The Daily Prophet - AI Edition ✨</title>
        <meta charset="utf-8">
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            
            body {{
                background: linear-gradient(135deg, #1a0000 0%, #330000 50%, #1a0000 100%);
                font-family: 'Garamond', 'Georgia', serif;
                color: #1a1a1a;
                line-height: 1.6;
            }}
            
            .newspaper {{
                max-width: 1200px;
                margin: 20px auto;
                background: #f9f6e2;
                border: 8px solid #8b4513;
                box-shadow: 0 0 40px rgba(0,0,0,0.8), inset 0 0 0 2px #d4af37;
            }}
            
            .header {{
                background: linear-gradient(135deg, #2c1810 0%, #1a0f05 100%);
                border-bottom: 4px solid #d4af37;
                padding: 30px 20px;
                text-align: center;
                color: #d4af37;
            }}
            
            .masthead {{
                font-size: 48px;
                font-weight: bold;
                text-shadow: 2px 2px 8px rgba(0,0,0,0.8);
                margin-bottom: 5px;
                letter-spacing: 3px;
            }}
            
            .tagline {{
                font-size: 14px;
                font-style: italic;
                color: #c9a961;
                letter-spacing: 2px;
            }}
            
            .stats-bar {{
                background: #2c1810;
                border-bottom: 2px solid #d4af37;
                padding: 15px 20px;
                display: flex;
                justify-content: space-around;
                color: #d4af37;
                font-size: 13px;
            }}
            
            .stat-item {{
                text-align: center;
            }}
            
            .stat-label {{
                font-size: 11px;
                opacity: 0.8;
            }}
            
            .stat-value {{
                font-size: 18px;
                font-weight: bold;
            }}
            
            .content {{
                padding: 30px;
            }}
            
            .source-section {{
                margin-bottom: 40px;
            }}
            
            .source-header {{
                background: linear-gradient(90deg, #8b4513 0%, #a0522d 100%);
                color: #f9f6e2;
                padding: 15px 20px;
                margin-bottom: 20px;
                border-left: 6px solid #d4af37;
                font-size: 24px;
                font-weight: bold;
                text-shadow: 1px 1px 2px rgba(0,0,0,0.5);
            }}
            
            .topics-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
                gap: 20px;
            }}
            
            .topic-card {{
                background: #fff;
                border: 2px solid #8b4513;
                padding: 20px;
                border-radius: 4px;
                box-shadow: 0 4px 8px rgba(0,0,0,0.1);
                transition: all 0.3s ease;
            }}
            
            .topic-card:hover {{
                box-shadow: 0 8px 16px rgba(0,0,0,0.2);
                border-color: #d4af37;
                transform: translateY(-2px);
            }}
            
            .holo-container {{
                position: relative;
                width: 200px;
                height: 150px;
                margin: 10px auto;
                overflow: hidden;
                border-radius: 8px;
                box-shadow: 0 0 20px rgba(212, 175, 55, 0.3);
            }}
            
            .holo-gif {{
                width: 100%;
                height: 100%;
                object-fit: cover;
                border-radius: 8px;
            }}
            
            .topic-rank {{
                display: inline-block;
                background: #8b4513;
                color: #f9f6e2;
                width: 32px;
                height: 32px;
                border-radius: 50%;
                text-align: center;
                line-height: 32px;
                font-weight: bold;
                margin-right: 10px;
            }}
            
            .topic-title {{
                font-size: 18px;
                font-weight: bold;
                color: #1a0000;
                margin-bottom: 10px;
                display: flex;
                align-items: center;
            }}
            
            .topic-meta {{
                font-size: 12px;
                color: #666;
                margin-bottom: 12px;
            }}
            
            .score-display {{
                background: #f0e6d2;
                border-left: 4px solid #d4af37;
                padding: 12px;
                margin-bottom: 12px;
                border-radius: 2px;
            }}
            
            .score-main {{
                font-size: 20px;
                font-weight: bold;
                color: #8b4513;
                margin-bottom: 8px;
            }}
            
            .score-breakdown {{
                display: grid;
                grid-template-columns: repeat(2, 1fr);
                gap: 6px;
                font-size: 11px;
            }}
            
            .score-component {{
                display: flex;
                justify-content: space-between;
                color: #666;
            }}
            
            .score-bar {{
                display: inline-block;
                height: 4px;
                background: #d4af37;
                margin-left: 4px;
                vertical-align: middle;
            }}
            
            .topic-type {{
                display: inline-block;
                background: #8b4513;
                color: #f9f6e2;
                padding: 4px 8px;
                font-size: 11px;
                border-radius: 3px;
                margin-right: 5px;
            }}
            
            .topic-link {{
                display: inline-block;
                margin-top: 10px;
                color: #0066cc;
                text-decoration: none;
                font-size: 12px;
                border-bottom: 1px solid #0066cc;
            }}
            
            .topic-link:hover {{
                color: #8b4513;
                border-color: #8b4513;
            }}
            
            .page-break {{
                page-break-after: always;
                margin: 40px 0;
                border-top: 3px dashed #8b4513;
                padding-top: 20px;
            }}
            
            .holo-frame {{
                position: relative;
                display: inline-block;
                width: 80px;
                height: 60px;
                margin-left: 10px;
                margin-bottom: 5px;
                overflow: hidden;
                border: 1px solid rgba(214,175,55,.5);
                border-radius: 6px;
                box-shadow: 0 0 15px rgba(117, 150, 255, .6),
                            inset 0 0 40px rgba(255, 255, 255, .1);
                background: linear-gradient(145deg, rgba(16, 11, 30, .5), rgba(28, 19, 50, .6));
                vertical-align: middle;
                animation: holo-pulse 3s ease-in-out infinite, holo-float 6s ease-in-out infinite;
                cursor: pointer;
                transition: all 0.3s ease;
            }}
            
            .holo-frame:hover {{
                transform: scale(1.1);
                box-shadow: 0 0 25px rgba(99, 214, 255, .9),
                            inset 0 0 60px rgba(255, 255, 255, .2);
            }}
            
            .holo-img {{
                width: 100%;
                height: 100%;
                object-fit: cover;
                display: block;
                mix-blend-mode: screen;
                animation: shimmer 4s ease-in-out infinite, holo-rotate 20s linear infinite;
                border-radius: 4px;
                filter: contrast(1.2) brightness(1.1);
            }}
            
            @keyframes holo-pulse {{
                0%, 100% {{ box-shadow: 0 0 15px rgba(117, 150, 255, .6), inset 0 0 40px rgba(255, 255, 255, .1); }}
                50% {{ box-shadow: 0 0 25px rgba(99, 214, 255, .8), inset 0 0 60px rgba(255, 255, 255, .2); }}
            }}
            
            @keyframes holo-float {{
                0%, 100% {{ transform: translateY(0px); }}
                50% {{ transform: translateY(-3px); }}
            }}
            
            @keyframes shimmer {{
                0%, 100% {{ filter: drop-shadow(0 0 0 #aaf) contrast(1.2) brightness(1.1); opacity: 0.96; }}
                50% {{ filter: drop-shadow(0 0 14px #80d4ff) contrast(1.4) brightness(1.2); opacity: 1; }}
            }}
            
            @keyframes holo-rotate {{
                from {{ transform: rotate(0deg); }}
                to {{ transform: rotate(360deg); }}
            }}
            
            .holo-overlay {{
                position: absolute;
                inset: 0;
                pointer-events: none;
                background: radial-gradient(circle at 20% 30%, rgba(99, 214, 255, .25), transparent 40%),
                            radial-gradient(circle at 80% 20%, rgba(255, 192, 203, .2), transparent 35%),
                            conic-gradient(from 0deg, transparent, rgba(255, 215, 0, .1), transparent);
                animation: sprite-glow 6s linear infinite, overlay-spin 15s linear infinite;
                border-radius: 4px;
            }}
            
            @keyframes sprite-glow {{
                from {{ opacity: .35; transform: translate(0,0) scale(1); }}
                to   {{ opacity: .15; transform: translate(10px,-5px) scale(1.1); }}
            }}
            
            @keyframes overlay-spin {{
                from {{ transform: rotate(0deg); }}
                to {{ transform: rotate(360deg); }}
            }}
            
            .holo-frame {{
                position: relative;
                overflow: hidden;
                border: 1px solid rgba(214,175,55,.5);
                border-radius: 10px;
                box-shadow: 0 0 30px rgba(117, 150, 255, .8),
                          inset 0 0 80px rgba(255, 255, 255, .15);
                background: linear-gradient(145deg, rgba(16, 11, 30, .5), rgba(28, 19, 50, .6));
            }}
            .holo-img {{
                width: 100%;
                height: auto;
                display: block;
                mix-blend-mode: screen;
                animation: shimmer 4s ease-in-out infinite;
            }}
            @keyframes shimmer {{
                0%, 100% {{ filter: drop-shadow(0 0 0 #aaf); opacity: 0.96; }}
                50% {{ filter: drop-shadow(0 0 28px #80d4ff); opacity: 1; }}
            }}
            .holo-overlay {{
                position: absolute;
                inset: 0;
                pointer-events: none;
                background: radial-gradient(circle at 20% 30%, rgba(99, 214, 255, .25), transparent 40%),
                          radial-gradient(circle at 80% 20%, rgba(255, 192, 203, .2), transparent 35%);
                animation: sprite-glow 6s linear infinite;
            }}
            @keyframes sprite-glow {{
                from {{ opacity: .35; transform: translate(0,0); }}
                to   {{ opacity: .15; transform: translate(20px,-20px); }}
            }}
        </style>
    </head>
    <body>
        <div class="newspaper">
            <div class="header">
                <div class="masthead">✨ THE DAILY PROPHET ✨</div>
                <div class="tagline">AI Craftspeople Guild Radar Edition</div>
            </div>
            
            <div class="stats-bar">
                <div class="stat-item">
                    <div class="stat-label">TOP TOPICS</div>
                    <div class="stat-value">{len(top_topics)}</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">SOURCES SCANNED</div>
                    <div class="stat-value">{len(topics_by_source)}</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">TOTAL ANALYZED</div>
                    <div class="stat-value">{len(cached_topics)}</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">LAST SCAN</div>
                    <div class="stat-value">{last_scan.strftime('%H:%M') if last_scan else 'Never'}</div>
                </div>
            </div>
            
            <div class="content">
    """
    
    # Display top 20 topics in global rank order
    html += '<div class="source-section"><div class="source-header">🔮 Top 20 Rising Topics - Cross-Source Rankings</div><div class="topics-grid">'
    
    for global_rank, topic in enumerate(top_topics, 1):
        score_comps = calculate_score_components(topic)
        score_total = topic.get('score', 0)
        source = topic.get('source', 'unknown')
        
        source_emoji = {
            'google_trends': '📊',
            'hackernews': '🔥',
            'reddit': '💬',
            'arxiv': '📚'
        }
        
        emoji = source_emoji.get(source, '📌')
        source_label = source.replace('_', ' ').title()
        
        html += f"""
        <div class="topic-card">
            <div class="topic-title">
                <span class="topic-rank">{global_rank}</span>
                {topic.get('title', 'Unknown')}
                """
        
        # Add holographic GIF inline with title if available
        if topic.get('holo_gif'):
            html += f'''<div class="holo-frame">
                    <img src="{topic['holo_gif']}" alt="Holographic overlay" class="holo-img" />
                    <div class="holo-overlay"></div>
                </div>'''
        
        html += f"""
            </div>
            <div class="topic-meta">
                {emoji} {source_label} | 💫 {topic.get('type', 'general').title()}
            </div>
            <div class="score-display">
                <div class="score-main">🎯 Score: {score_total:.2f}</div>
                <div class="score-breakdown">
                    <div class="score-component">
                        <span>⚡ Velocity</span>
                        <span>{score_comps['velocity']:.1f}%</span>
                    </div>
                    <div class="score-component">
                        <span>🌟 Freshness</span>
                        <span>{score_comps['freshness']:.1f}%</span>
                    </div>
                    <div class="score-component">
                        <span>🎯 Relevance</span>
                        <span>{score_comps['relevance']:.1f}%</span>
                    </div>
                    <div class="score-component">
                        <span>📈 Volume</span>
                        <span>{score_comps['volume']:.1f}%</span>
                    </div>
                </div>
            </div>
            <div>
                <span class="topic-type">{topic.get('type', 'general').upper()}</span>
            </div>
            <div class="topic-meta">
                Engagement: {topic.get('engagement', 0)} | Age: {topic.get('age_hours', 0)}h
            </div>
        """
        
        if topic.get('url'):
            html += f'<a href="{topic.get("url", "#")}" class="topic-link" target="_blank">Read More →</a>'
        
        html += '</div>'
    
    html += '</div></div>'
    
    html += """
            </div>
        </div>
    </body>
    </html>
    """
    
    return html

@app.route('/api/topics')
def api_topics():
    return jsonify({
        'topics': cached_topics,
        'last_scan': last_scan.isoformat() if last_scan else None,
        'count': len(cached_topics)
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
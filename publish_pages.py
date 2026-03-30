#!/usr/bin/env python3
"""
publish_pages.py — converts output/briefs/*.md → docs/index.html for GitHub Pages.
Run this after generating a brief to update the public site.
"""
import os
import re
from pathlib import Path
from datetime import datetime

BRIEFS_DIR = Path("output/briefs")
DOCS_DIR = Path("docs")
DOCS_DIR.mkdir(exist_ok=True)


def md_to_html(md: str) -> str:
    """Minimal markdown → HTML for brief content."""
    html = ""
    for line in md.splitlines():
        if line.startswith("# "):
            html += f"<h1>{line[2:]}</h1>\n"
        elif line.startswith("## "):
            html += f"<h2>{line[3:]}</h2>\n"
        elif line.startswith("*") and line.endswith("*") and not line.startswith("**"):
            html += f"<p class='subtitle'>{line.strip('*')}</p>\n"
        elif line.startswith("🔮 **") or (line.startswith("🔮") and "**" in line):
            html += f"<p class='lede'>{line}</p>\n"
        elif line.startswith("- **"):
            # topic line: - **Title** (Score: X, Source: Y)
            m = re.match(r"- \*\*(.+?)\*\*\s*(.*)", line)
            if m:
                title = m.group(1)
                meta = m.group(2)
                html += f"<div class='topic-title'>✦ {title}</div><div class='topic-meta'>{meta}</div>\n"
        elif line.startswith("  - http"):
            url = line.strip().lstrip("- ")
            html += f"<div class='topic-url'><a href='{url}' target='_blank' rel='noopener'>{url}</a></div>\n"
        elif re.match(r"\*\*\d+\.", line):
            # numbered list from brief.py format
            html += f"<div class='topic-title'>{line}</div>\n"
        elif line.strip() == "":
            html += "<div class='spacer'></div>\n"
        else:
            html += f"<p>{line}</p>\n"
    return html


def build_site():
    brief_files = sorted(BRIEFS_DIR.glob("*.md"), reverse=True)

    if not brief_files:
        print("No briefs found.")
        return

    # Build archive list
    archive_items = ""
    for f in brief_files:
        date = f.stem
        archive_items += f'<li><a href="#brief-{date}" onclick="showBrief(\'{date}\')">{date}</a></li>\n'

    # Build brief sections
    brief_sections = ""
    for i, f in enumerate(brief_files):
        date = f.stem
        content = f.read_text()
        html_content = md_to_html(content)
        display = "block" if i == 0 else "none"
        brief_sections += f'<section id="brief-{date}" class="brief-section" style="display:{display}">\n{html_content}\n</section>\n'

    latest_date = brief_files[0].stem
    generated = datetime.now().strftime("%Y-%m-%d %H:%M UTC")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>The Daily Brief — AI Craftspeople Guild</title>
  <style>
    :root {{
      --bg: #0f0f1a;
      --surface: #1a1a2e;
      --surface2: #16213e;
      --accent: #c9a84c;
      --accent2: #8b4513;
      --text: #f4e4c1;
      --text-muted: #a89070;
      --link: #d4b96a;
      --border: rgba(201,168,76,0.25);
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: var(--bg);
      color: var(--text);
      font-family: 'Georgia', 'Times New Roman', serif;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }}
    header {{
      background: linear-gradient(135deg, var(--surface) 0%, var(--accent2) 100%);
      border-bottom: 1px solid var(--border);
      padding: 28px 40px 20px;
      text-align: center;
    }}
    header h1 {{
      font-size: 2.6rem;
      letter-spacing: 0.04em;
      color: var(--accent);
      text-shadow: 0 0 20px rgba(201,168,76,0.4);
      animation: glow 3s ease-in-out infinite alternate;
    }}
    @keyframes glow {{
      from {{ text-shadow: 0 0 10px rgba(201,168,76,0.3); }}
      to   {{ text-shadow: 0 0 25px rgba(201,168,76,0.7); }}
    }}
    header p {{ color: var(--text-muted); margin-top: 6px; font-style: italic; }}
    .layout {{
      display: flex;
      flex: 1;
      max-width: 1200px;
      width: 100%;
      margin: 0 auto;
      padding: 30px 20px;
      gap: 30px;
    }}
    aside {{
      width: 200px;
      flex-shrink: 0;
    }}
    aside h3 {{
      font-size: 0.85rem;
      text-transform: uppercase;
      letter-spacing: 0.12em;
      color: var(--text-muted);
      margin-bottom: 12px;
      border-bottom: 1px solid var(--border);
      padding-bottom: 6px;
    }}
    aside ul {{ list-style: none; }}
    aside ul li {{ margin-bottom: 6px; }}
    aside ul li a {{
      color: var(--link);
      text-decoration: none;
      font-size: 0.9rem;
      padding: 4px 8px;
      border-radius: 4px;
      display: block;
      transition: background 0.2s;
    }}
    aside ul li a:hover {{ background: var(--border); }}
    aside ul li a.active {{ background: var(--border); color: var(--accent); }}
    main {{
      flex: 1;
      min-width: 0;
    }}
    .brief-section h1 {{
      font-size: 1.9rem;
      color: var(--accent);
      margin-bottom: 4px;
    }}
    .brief-section .subtitle {{
      color: var(--text-muted);
      font-style: italic;
      margin-bottom: 18px;
    }}
    .brief-section .lede {{
      font-size: 1.05rem;
      color: var(--text);
      margin-bottom: 20px;
      padding: 12px 16px;
      background: var(--surface2);
      border-left: 3px solid var(--accent);
      border-radius: 0 6px 6px 0;
    }}
    .brief-section h2 {{
      font-size: 1.1rem;
      color: var(--accent);
      text-transform: uppercase;
      letter-spacing: 0.08em;
      margin: 24px 0 10px;
      border-bottom: 1px solid var(--border);
      padding-bottom: 4px;
    }}
    .topic-title {{
      font-weight: bold;
      color: var(--text);
      margin-top: 14px;
      font-size: 1rem;
    }}
    .topic-meta {{
      color: var(--text-muted);
      font-size: 0.82rem;
      margin-top: 2px;
    }}
    .topic-url a {{
      color: var(--link);
      font-size: 0.78rem;
      word-break: break-all;
      text-decoration: none;
    }}
    .topic-url a:hover {{ text-decoration: underline; }}
    .spacer {{ height: 6px; }}
    footer {{
      text-align: center;
      padding: 16px;
      color: var(--text-muted);
      font-size: 0.78rem;
      border-top: 1px solid var(--border);
    }}
    @media (max-width: 640px) {{
      .layout {{ flex-direction: column; }}
      aside {{ width: 100%; }}
      header h1 {{ font-size: 1.8rem; }}
    }}
  </style>
</head>
<body>
  <header>
    <h1>🔮 The Daily Brief</h1>
    <p>AI Craftspeople Guild — Rising Trends in AI</p>
  </header>
  <div class="layout">
    <aside>
      <h3>Archive</h3>
      <ul id="archive-list">
{archive_items}      </ul>
    </aside>
    <main id="brief-container">
{brief_sections}    </main>
  </div>
  <footer>Updated {generated} &nbsp;·&nbsp; <a href="https://github.com/Mysticbirdie/Guild" style="color:inherit">Guild on GitHub</a></footer>
  <script>
    function showBrief(date) {{
      document.querySelectorAll('.brief-section').forEach(s => s.style.display = 'none');
      document.querySelectorAll('#archive-list a').forEach(a => a.classList.remove('active'));
      const section = document.getElementById('brief-' + date);
      if (section) section.style.display = 'block';
      const link = document.querySelector('#archive-list a[href="#brief-' + date + '"]');
      if (link) link.classList.add('active');
      window.scrollTo(0, 0);
    }}
    // Mark today's link active on load
    const firstLink = document.querySelector('#archive-list a');
    if (firstLink) firstLink.classList.add('active');
  </script>
</body>
</html>"""

    out = DOCS_DIR / "index.html"
    out.write_text(html)
    print(f"Published {len(brief_files)} brief(s) → {out}")


if __name__ == "__main__":
    build_site()

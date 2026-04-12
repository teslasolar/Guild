"""
Guild character scene GIF generator — 100% free, no API keys needed.

Characters drawn with Pillow primitives, animated 16 frames, looping:

  🤖🐭  Robot Mouse   — AI / ML / model / neural stories
  🦉🔮  Wizard Owl    — research / paper / discovery / arxiv
  💻✨  MacBook Coder — code / build / craft / deploy / tool
  🪄🫧  Cauldron      — automation / pipeline / brew / experiment
  📬🦉  Owl Courier   — news / brief / post / report / deliver
  🤖🤝  Robot Crowd   — guild / community / team / collaboration

Scene is picked automatically from headline + summary keywords.
All scenes use the warm Guild parchment palette with accent glow.
"""

import os
import math
import random
import hashlib
from PIL import Image, ImageDraw, ImageFont
from typing import Tuple


# ── Palette ────────────────────────────────────────────────────────────────

PARCHMENT    = (240, 225, 185)
PARCHMENT_DK = (210, 190, 145)
INK          = (40,  25,  10)

TOPIC_ACCENTS = {
    "ai":         (100, 200, 255),
    "ml":         (150, 100, 255),
    "model":      (100, 180, 255),
    "neural":     (80,  160, 255),
    "llm":        (100, 200, 255),
    "gpt":        (100, 200, 255),
    "code":       (50,  220, 120),
    "build":      (50,  220, 120),
    "craft":      (255, 200,  50),
    "deploy":     (50,  220, 120),
    "tool":       (50,  220, 120),
    "news":       (255, 160,  60),
    "brief":      (255, 160,  60),
    "post":       (255, 160,  60),
    "report":     (255, 160,  60),
    "brew":       (80,  220, 180),
    "automat":    (80,  220, 180),
    "pipeline":   (80,  220, 180),
    "experiment": (80,  220, 180),
    "research":   (180, 100, 255),
    "discovery":  (180, 100, 255),
    "paper":      (180, 100, 255),
    "arxiv":      (180, 100, 255),
    "guild":      (220, 170,  40),
    "community":  (220, 170,  40),
    "team":       (220, 170,  40),
    "collaborat": (220, 170,  40),
    "default":    (200, 150, 255),
}


def _pick_accent(text: str) -> Tuple[int, int, int]:
    low = text.lower()
    for key, color in TOPIC_ACCENTS.items():
        if key in low:
            return color
    return TOPIC_ACCENTS["default"]


def _seed(text: str) -> int:
    return int(hashlib.md5(text.encode()).hexdigest(), 16) % 100_000


def _osc(frame: int, total: int, lo: float = -1.0, hi: float = 1.0) -> float:
    """Smooth sine oscillation between lo and hi."""
    t = math.sin(2 * math.pi * frame / total)
    return lo + (hi - lo) * (t + 1) / 2


def _load_font(size: int) -> ImageFont.ImageFont:
    for path in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf",
    ]:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    return ImageFont.load_default()


# ── Shared helpers ─────────────────────────────────────────────────────────

def _parchment_bg(W: int, H: int, rng: random.Random) -> Image.Image:
    """Warm parchment background with subtle paper grain and vignette."""
    img = Image.new("RGB", (W, H), PARCHMENT)
    draw = ImageDraw.Draw(img)
    for _ in range(400):
        x, y = rng.randint(0, W), rng.randint(0, H)
        shade = rng.randint(-15, 15)
        c = tuple(max(0, min(255, v + shade)) for v in PARCHMENT_DK)
        draw.point((x, y), fill=c)
    # Edge vignette
    for i in range(40):
        a = i * 4
        pad = i * 3
        draw.rectangle([pad, pad, W - pad, H - pad],
                       outline=(180, 150, 100))
    return img


def _glow_circle(draw: ImageDraw.Draw, cx: int, cy: int, r: int,
                 color: Tuple, alpha_max: int = 70):
    for i in range(r, 0, -5):
        a = int(alpha_max * (1 - i / r))
        draw.ellipse([cx - i, cy - i, cx + i, cy + i], fill=(*color, a))


def _draw_caption(draw: ImageDraw.Draw, text: str, W: int, H: int,
                  accent: Tuple):
    """Wrapped caption banner at the bottom."""
    font = _load_font(18)
    words = text.split()
    lines, cur = [], []
    for w in words:
        test = " ".join(cur + [w])
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] > W - 24 and cur:
            lines.append(" ".join(cur))
            cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(" ".join(cur))

    banner_h = len(lines) * 24 + 14
    by = H - banner_h - 8
    draw.rectangle([8, by, W - 8, H - 8], fill=(35, 20, 8))
    draw.rectangle([8, by, W - 8, H - 8], outline=(*accent, 200), width=2)
    for i, line in enumerate(lines):
        y = by + 7 + i * 24
        for dx, dy in [(-1, -1), (1, 1)]:
            draw.text((W // 2 + dx, y + dy), line,
                      fill=(0, 0, 0, 160), font=font, anchor="mt")
        draw.text((W // 2, y), line, fill=(*accent, 255), font=font, anchor="mt")


# ── SCENE 1: Robot Mouse ──────────────────────────────────────────────────
# Used for: AI / ML / model / neural / LLM stories

def scene_robot_mouse(frame: int, total: int, W: int, H: int,
                      accent: Tuple, rng: random.Random) -> Image.Image:
    img = _parchment_bg(W, H, rng)
    draw = ImageDraw.Draw(img, "RGBA")
    cx = W // 2
    body_y = H // 2 + 25
    phase = _osc(frame, total)

    _glow_circle(draw, cx, body_y - 20, 95, accent, 55)

    # Body (rounded rect, metallic grey)
    bw, bh = 70, 80
    draw.rounded_rectangle([cx - bw, body_y - bh // 2, cx + bw, body_y + bh // 2],
                           radius=20, fill=(158, 163, 173), outline=(100, 105, 115), width=2)
    # Chest panel
    draw.rounded_rectangle([cx - 28, body_y - 24, cx + 28, body_y + 24],
                           radius=6, fill=(75, 80, 92), outline=(*accent, 200), width=1)
    # LED dots (pulse with frame)
    led_a = int(160 + 80 * phase)
    for lx in [cx - 14, cx, cx + 14]:
        draw.ellipse([lx - 5, body_y - 10, lx + 5, body_y],
                     fill=(*accent, led_a))

    # Head
    hr = 38
    head_cy = body_y - bh // 2 - hr + 6
    draw.ellipse([cx - hr, head_cy - hr, cx + hr, head_cy + hr],
                 fill=(158, 163, 173), outline=(100, 105, 115), width=2)

    # Mouse ears with inner accent circle
    for ex, ey in [(cx - 30, head_cy - hr - 6), (cx + 30, head_cy - hr - 6)]:
        draw.ellipse([ex - 15, ey - 15, ex + 15, ey + 15],
                     fill=(138, 143, 153), outline=(90, 95, 105), width=2)
        draw.ellipse([ex - 8, ey - 8, ex + 8, ey + 8], fill=(*accent, 190))

    # Eyes — blink every 8 frames
    blink = (frame % 8 == 0)
    eye_a = int(200 + 55 * phase)
    for eye_x in [cx - 15, cx + 15]:
        if blink:
            draw.line([(eye_x - 8, head_cy), (eye_x + 8, head_cy)],
                      fill=(*accent, 220), width=3)
        else:
            draw.ellipse([eye_x - 9, head_cy - 9, eye_x + 9, head_cy + 9],
                         fill=(20, 20, 30))
            draw.ellipse([eye_x - 6, head_cy - 6, eye_x + 6, head_cy + 6],
                         fill=(*accent, eye_a))
            draw.ellipse([eye_x - 2, head_cy - 7, eye_x + 1, head_cy - 4],
                         fill=(255, 255, 255, 200))   # specular

    # Nose
    draw.ellipse([cx - 5, head_cy + 16, cx + 5, head_cy + 24], fill=(75, 80, 92))

    # Wagging tail
    swing = int(28 * math.sin(2 * math.pi * frame / total))
    draw.line([(cx + bw, body_y + 8),
               (cx + bw + 28, body_y + 22 + swing // 2),
               (cx + bw + 48, body_y + 38 + swing)],
              fill=(118, 123, 133), width=6)
    draw.line([(cx + bw, body_y + 8),
               (cx + bw + 28, body_y + 22 + swing // 2),
               (cx + bw + 48, body_y + 38 + swing)],
              fill=(178, 183, 193), width=2)

    # Arms — slight lift oscillation
    arm_lift = int(8 * phase)
    # Left arm → tiny laptop
    lax, lay = cx - bw - 32, body_y - 22 - arm_lift
    draw.line([(cx - bw, body_y - 5), (lax, lay)], fill=(138, 143, 153), width=11)
    # Laptop screen
    draw.rounded_rectangle([lax - 23, lay - 15, lax + 23, lay + 9],
                           radius=3, fill=(45, 45, 55), outline=(75, 75, 85), width=1)
    sg = int(90 + 70 * phase)
    draw.rectangle([lax - 19, lay - 12, lax + 19, lay + 4], fill=(*accent, sg))
    # Scrolling code lines on screen
    for li in range(3):
        ly_code = lay - 9 + li * 6
        lw_code = rng.randint(6, 28)
        draw.rectangle([lax - 15, ly_code, lax - 15 + lw_code, ly_code + 2],
                       fill=(255, 255, 255, 160))
    # Right arm raised
    draw.line([(cx + bw, body_y - 5), (cx + bw + 28, body_y - 18 - arm_lift)],
              fill=(138, 143, 153), width=11)

    # Sparkle dots floating around
    for _ in range(5):
        sx = rng.randint(cx - 90, cx + 90)
        sy = rng.randint(head_cy - 80, body_y - 30)
        sr = rng.randint(1, 4)
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                     fill=(*accent, rng.randint(100, 210)))

    return img.convert("RGBA")


# ── SCENE 2: Wizard Owl ───────────────────────────────────────────────────
# Used for: research / paper / discovery / arxiv

def scene_wizard_owl(frame: int, total: int, W: int, H: int,
                     accent: Tuple, rng: random.Random) -> Image.Image:
    img = _parchment_bg(W, H, rng)
    draw = ImageDraw.Draw(img, "RGBA")
    cx, cy = W // 2, H // 2 + 20
    phase = _osc(frame, total)

    _glow_circle(draw, cx, cy - 15, 105, accent, 45)

    # Body
    body = [(cx, cy + 70), (cx - 55, cy + 18),
            (cx - 46, cy - 48), (cx + 46, cy - 48), (cx + 55, cy + 18)]
    draw.polygon(body, fill=(162, 118, 68), outline=(100, 72, 38), width=2)
    # Feather texture on body
    for fy in range(cy - 36, cy + 58, 14):
        draw.arc([cx - 38, fy - 8, cx + 38, fy + 8], 0, 180,
                 fill=(110, 78, 38), width=2)

    # Wing flap
    wing_up = int(20 * math.sin(2 * math.pi * frame / total))
    lw = [(cx - 46, cy - 28), (cx - 92, cy - 8 - wing_up), (cx - 68, cy + 32)]
    rw = [(cx + 46, cy - 28), (cx + 92, cy - 8 - wing_up), (cx + 68, cy + 32)]
    draw.polygon(lw, fill=(128, 92, 48), outline=(88, 62, 28), width=1)
    draw.polygon(rw, fill=(128, 92, 48), outline=(88, 62, 28), width=1)

    # Head
    hr = 40
    head_cy = cy - 50 - hr + 12
    draw.ellipse([cx - hr, head_cy - hr, cx + hr, head_cy + hr],
                 fill=(162, 118, 68), outline=(100, 72, 38), width=2)

    # Ear tufts
    for tx, ty in [(cx - 23, head_cy - hr + 4), (cx + 23, head_cy - hr + 4)]:
        draw.polygon([(tx - 9, ty), (tx, ty - 22), (tx + 9, ty)],
                     fill=(128, 92, 48))

    # Wizard hat (slight sway)
    hat_tilt = int(7 * math.sin(2 * math.pi * frame / total))
    draw.rectangle([cx - 44, head_cy - hr + 2, cx + 44, head_cy - hr + 10],
                   fill=(28, 18, 48))
    crown = [(cx - 22 + hat_tilt, head_cy - hr + 2),
             (cx + 22 + hat_tilt, head_cy - hr + 2),
             (cx + 7 + hat_tilt, head_cy - hr - 58),
             (cx - 7 + hat_tilt, head_cy - hr - 58)]
    draw.polygon(crown, fill=(38, 28, 62))
    draw.polygon(crown, outline=(*accent, 150), width=1)
    # Hat star (pulses)
    star_r = int(7 + 3 * phase)
    draw.ellipse([cx + hat_tilt - star_r, head_cy - hr - 40 - star_r,
                  cx + hat_tilt + star_r, head_cy - hr - 40 + star_r],
                 fill=(*accent, 210))

    # Big owl eyes + glasses frames
    blink = (frame % 10 == 0)
    for eye_x in [cx - 16, cx + 16]:
        draw.ellipse([eye_x - 14, head_cy - 14, eye_x + 14, head_cy + 14],
                     fill=None, outline=(*accent, 200), width=3)
        if blink:
            draw.arc([eye_x - 11, head_cy - 2, eye_x + 11, head_cy + 8],
                     0, 180, fill=(75, 50, 18), width=3)
        else:
            draw.ellipse([eye_x - 10, head_cy - 10, eye_x + 10, head_cy + 10],
                         fill=(252, 248, 222))
            draw.ellipse([eye_x - 6, head_cy - 6, eye_x + 6, head_cy + 6],
                         fill=(35, 18, 5))
            draw.ellipse([eye_x - 4, head_cy - 4, eye_x + 4, head_cy + 4],
                         fill=(*accent, 210))
            draw.ellipse([eye_x - 2, head_cy - 7, eye_x, head_cy - 5],
                         fill=(255, 255, 255))
    # Glasses bridge
    draw.line([(cx - 2, head_cy), (cx + 2, head_cy)], fill=(*accent, 200), width=2)

    # Beak
    draw.polygon([(cx - 6, head_cy + 10), (cx + 6, head_cy + 10), (cx, head_cy + 23)],
                 fill=(218, 158, 48))

    # Unrolling scroll in talons
    scroll_unroll = int(30 + 22 * phase)
    scroll_y = cy + 60
    draw.rounded_rectangle([cx - scroll_unroll - 18, scroll_y - 14,
                            cx + scroll_unroll + 18, scroll_y + 14],
                           radius=8, fill=(232, 212, 162),
                           outline=(155, 125, 75), width=2)
    for li in range(3):
        ly = scroll_y - 7 + li * 7
        draw.line([(cx - scroll_unroll + 4, ly), (cx + scroll_unroll - 4, ly)],
                  fill=(75, 55, 28, 160), width=1)

    # Floating sparkles
    for _ in range(6):
        sx = rng.randint(cx - 110, cx + 110)
        sy = rng.randint(head_cy - 90, cy - 25)
        sr = rng.randint(2, 5)
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                     fill=(*accent, rng.randint(100, 220)))

    return img.convert("RGBA")


# ── SCENE 3: MacBook Coder ────────────────────────────────────────────────
# Used for: code / build / craft / deploy / tool

def scene_macbook_coder(frame: int, total: int, W: int, H: int,
                        accent: Tuple, rng: random.Random) -> Image.Image:
    img = _parchment_bg(W, H, rng)
    draw = ImageDraw.Draw(img, "RGBA")
    cx, cy = W // 2, H // 2 + 15
    phase = _osc(frame, total)

    _glow_circle(draw, cx, cy, 135, accent, 40)

    # MacBook lid
    lid_w, lid_h = 165, 110
    lid_x, lid_y = cx - lid_w, cy - lid_h - 8
    draw.rounded_rectangle([lid_x, lid_y, lid_x + lid_w * 2, lid_y + lid_h],
                           radius=9, fill=(48, 48, 54), outline=(78, 78, 88), width=3)
    # Screen
    sg = int(55 + 40 * phase)
    draw.rounded_rectangle([lid_x + 8, lid_y + 8, lid_x + lid_w * 2 - 8, lid_y + lid_h - 8],
                           radius=4, fill=(*accent, sg))

    # Scrolling code lines
    scroll_off = (frame * 4) % 60
    code_palette = [(50, 220, 120), (100, 200, 255), (220, 180, 50),
                    (255, 100, 80), (200, 150, 255), (255, 200, 50)]
    for li in range(12):
        line_y = lid_y + 14 + li * 9 - scroll_off
        if lid_y + 10 <= line_y <= lid_y + lid_h - 12:
            lw = rng.randint(28, lid_w * 2 - 44)
            lc = code_palette[li % len(code_palette)]
            draw.rectangle([lid_x + 14, line_y, lid_x + 14 + lw, line_y + 4],
                           fill=(*lc, 200))

    # Apple logo (glowing)
    alx, aly = lid_x + lid_w, lid_y - 4
    draw.ellipse([alx - 9, aly - 9, alx + 9, aly + 9], fill=(*accent, 130))

    # Keyboard base
    base_w = lid_w * 2 + 24
    base_h = 50
    base_x = cx - base_w // 2
    base_y = cy - 10
    draw.rounded_rectangle([base_x, base_y, base_x + base_w, base_y + base_h],
                           radius=6, fill=(52, 52, 58), outline=(78, 78, 88), width=2)

    # Key grid
    for row in range(3):
        for col in range(13):
            kx = base_x + 10 + col * 14
            ky = base_y + 7 + row * 12
            # Occasional key-press highlight for animation
            lit = (frame % 3 == 0 and rng.random() < 0.15 and row == 0)
            draw.rounded_rectangle([kx, ky, kx + 11, ky + 8], radius=2,
                                   fill=(*accent, 150) if lit else (88, 88, 98))

    # Trackpad
    draw.rounded_rectangle([cx - 32, base_y + 36, cx + 32, base_y + 47],
                           radius=4, fill=(68, 68, 78))

    # Flying code snippets upward
    snippets = ["def ", "() →", "AI()", "{ }", "λx:x"]
    sf = _load_font(13)
    for i, snip in enumerate(snippets):
        fly_x = lid_x + 20 + i * 50
        fly_y = lid_y - 12 - int((frame + i * 3) % total * 2.5)
        sa = max(20, 200 - int((frame + i * 3) % total * 8))
        draw.text((fly_x, fly_y), snip, fill=(*accent, sa), font=sf)

    return img.convert("RGBA")


# ── SCENE 4: Bubbling Cauldron ────────────────────────────────────────────
# Used for: automation / pipeline / brew / experiment

def scene_cauldron(frame: int, total: int, W: int, H: int,
                   accent: Tuple, rng: random.Random) -> Image.Image:
    img = _parchment_bg(W, H, rng)
    draw = ImageDraw.Draw(img, "RGBA")
    cx, cy = W // 2, H // 2 + 40
    phase = _osc(frame, total)

    _glow_circle(draw, cx, cy - 15, 125, accent, 48)

    # Tri-pod legs
    for lx in [cx - 46, cx, cx + 46]:
        draw.line([(lx, cy + 32), (lx + (lx - cx) // 3, cy + 68)],
                  fill=(58, 48, 38), width=9)

    # Cauldron body
    cw, ch = 108, 88
    draw.ellipse([cx - cw, cy - ch // 2, cx + cw, cy + ch // 2],
                 fill=(42, 38, 48), outline=(68, 62, 72), width=3)
    # Rim
    draw.arc([cx - cw, cy - ch // 2, cx + cw, cy + ch // 2],
             200, 340, fill=(*accent, 130), width=5)

    # Liquid surface (animated wave)
    liquid_y = cy - ch // 2 + 20
    liq = tuple(int(c * 0.65) for c in accent)
    for x in range(cx - cw + 10, cx + cw - 10, 2):
        wave = int(6 * math.sin((x + frame * 7) / 10))
        draw.point((x, liquid_y + wave), fill=(*liq, 230))
        draw.point((x, liquid_y + wave + 1), fill=(*liq, 160))

    # Rising bubbles (5 staggered)
    for bx, bstart, br in [(cx - 32, 0, 7), (cx + 22, 4, 5),
                            (cx - 6, 8, 9), (cx + 46, 11, 5), (cx - 56, 13, 4)]:
        bt = (frame + bstart) % total
        by = liquid_y - int((bt / total) * (ch // 2 + 55))
        ba = int(210 * (1 - bt / total))
        if by > cy - ch - 5:
            draw.ellipse([bx - br, by - br, bx + br, by + br],
                         fill=(*accent, ba), outline=(*accent, min(255, ba + 30)), width=1)

    # Steam wisps
    for i in range(5):
        st = (frame + i * 3) % total
        sx = cx - 60 + i * 30
        steam_top = liquid_y - int(st / total * 85) - 10
        sa = int(130 * (1 - st / total))
        draw.arc([sx - 8, steam_top, sx + 8, steam_top + 20],
                 0, 180, fill=(200, 200, 218, sa), width=2)
        draw.arc([sx - 6, steam_top + 15, sx + 6, steam_top + 32],
                 180, 360, fill=(200, 200, 218, sa // 2), width=2)

    # Spinning gears on either side
    for gi, (gx, gy) in enumerate([(cx - 82, cy - 68), (cx + 78, cy - 58)]):
        angle = frame * 12 + gi * 60
        gr = 18
        for tooth in range(8):
            ta = math.radians(angle + tooth * 45)
            draw.line([(gx + (gr - 5) * math.cos(ta), gy + (gr - 5) * math.sin(ta)),
                       (gx + (gr + 6) * math.cos(ta), gy + (gr + 6) * math.sin(ta))],
                      fill=(*accent, 168), width=4)
        draw.ellipse([gx - gr, gy - gr, gx + gr, gy + gr],
                     fill=None, outline=(*accent, 185), width=3)
        draw.ellipse([gx - 5, gy - 5, gx + 5, gy + 5], fill=(*accent, 200))

    return img.convert("RGBA")


# ── SCENE 5: Owl Courier ──────────────────────────────────────────────────
# Used for: news / brief / post / report / deliver

def scene_owl_courier(frame: int, total: int, W: int, H: int,
                      accent: Tuple, rng: random.Random) -> Image.Image:
    img = _parchment_bg(W, H, rng)
    draw = ImageDraw.Draw(img, "RGBA")

    # Owl flies across frame
    ox = int((frame / total) * (W + 80)) - 40
    oy = H // 2 - 28 + int(22 * math.sin(2 * math.pi * frame / total))
    wing_phase = _osc(frame, total, -1, 1)

    _glow_circle(draw, ox, oy, 72, accent, 38)

    # Body
    draw.polygon([(ox, oy + 35), (ox - 26, oy + 10),
                  (ox - 20, oy - 26), (ox + 20, oy - 26), (ox + 26, oy + 10)],
                 fill=(178, 138, 82), outline=(118, 88, 42), width=2)

    # Wing flap
    w_up = int(38 * wing_phase)
    draw.polygon([(ox - 20, oy), (ox - 72, oy - 18 - w_up), (ox - 40, oy + 26)],
                 fill=(142, 102, 52), outline=(98, 68, 28))
    draw.polygon([(ox + 20, oy), (ox + 72, oy - 18 - w_up), (ox + 40, oy + 26)],
                 fill=(142, 102, 52), outline=(98, 68, 28))

    # Head
    hr = 22
    draw.ellipse([ox - hr, oy - 26 - hr, ox + hr, oy - 26 + hr],
                 fill=(178, 138, 82), outline=(118, 88, 42), width=2)

    # Eyes
    blink = (frame % 7 == 0)
    for ex in [ox - 9, ox + 9]:
        ey = oy - 26
        draw.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(252, 248, 218))
        if blink:
            draw.line([(ex - 5, ey), (ex + 5, ey)], fill=(55, 38, 8), width=3)
        else:
            draw.ellipse([ex - 4, ey - 4, ex + 4, ey + 4], fill=(28, 18, 6))
            draw.ellipse([ex - 2, ey - 2, ex + 2, ey + 2], fill=(*accent, 205))

    # Beak
    draw.polygon([(ox - 4, oy - 20), (ox + 4, oy - 20), (ox, oy - 12)],
                 fill=(215, 155, 48))

    # Envelope with Guild wax seal in talons
    ley = oy + 40
    draw.rectangle([ox - 26, ley - 13, ox + 26, ley + 13],
                   fill=(235, 218, 168), outline=(155, 125, 68), width=2)
    draw.polygon([(ox - 26, ley - 13), (ox, ley - 2), (ox + 26, ley - 13)],
                 fill=None, outline=(155, 125, 68), width=1)
    draw.ellipse([ox - 7, ley - 5, ox + 7, ley + 5], fill=(*accent, 230))
    draw.text((ox, ley), "G", fill=INK, font=_load_font(8), anchor="mm")

    # Star trail behind the owl
    for i in range(10):
        tx = ox - 22 - i * 14
        ty = oy + int(4 * math.sin((frame - i) / 3))
        ta = max(0, 210 - i * 22)
        tr = max(1, 5 - i // 2)
        draw.ellipse([tx - tr, ty - tr, tx + tr, ty + tr], fill=(*accent, ta))

    # Clouds in background
    for i, (bcx, bcy, br) in enumerate([(W // 4, H // 5, 32),
                                         (3 * W // 4, H // 4, 26),
                                         (W // 2, H // 6, 20)]):
        drift = int(4 * math.sin((frame + i * 4) / 5))
        for off in [(-14, 0), (0, -7), (14, 0), (0, 7)]:
            draw.ellipse([bcx + off[0] + drift - br // 2, bcy + off[1] - br // 2,
                          bcx + off[0] + drift + br // 2, bcy + off[1] + br // 2],
                         fill=(248, 238, 208, 185))

    return img.convert("RGBA")


# ── SCENE 6: Robot Crowd ──────────────────────────────────────────────────
# Used for: guild / community / team / collaboration

def scene_robot_crowd(frame: int, total: int, W: int, H: int,
                      accent: Tuple, rng: random.Random) -> Image.Image:
    img = _parchment_bg(W, H, rng)
    draw = ImageDraw.Draw(img, "RGBA")
    phase = _osc(frame, total)

    _glow_circle(draw, W // 2, H // 2, 145, accent, 38)

    # Table
    table_y = H * 2 // 3
    draw.rounded_rectangle([28, table_y, W - 28, table_y + 14],
                           radius=5, fill=(155, 125, 78), outline=(118, 92, 48), width=2)

    # Three robots with staggered bob
    for i, rx in enumerate([W // 4, W // 2, 3 * W // 4]):
        bob = int(7 * math.sin(2 * math.pi * frame / total + i * 2.1))
        ry = table_y - 12 + bob

        # Body
        draw.rounded_rectangle([rx - 22, ry - 52, rx + 22, ry],
                               radius=9, fill=(152, 158, 168), outline=(98, 103, 113), width=2)
        # Chest LED strip
        la = int(145 + 85 * math.sin(2 * math.pi * frame / total + i * 2))
        draw.rectangle([rx - 14, ry - 34, rx + 14, ry - 26], fill=(*accent, la))

        # Head
        draw.rounded_rectangle([rx - 18, ry - 82, rx + 18, ry - 54],
                               radius=8, fill=(162, 168, 178), outline=(98, 103, 113), width=2)

        # Antennae with LED tips
        for ax in [rx - 12, rx + 12]:
            ant_tip_x = ax + (ax - rx) // 2
            draw.line([(ax, ry - 82), (ant_tip_x, ry - 98)],
                      fill=(118, 123, 133), width=3)
            draw.ellipse([ant_tip_x - 4, ry - 102, ant_tip_x + 4, ry - 94],
                         fill=(*accent, 185))

        # Eyes — each robot blinks at different frames
        blink = (frame % 8 == i * 2)
        for ex in [rx - 8, rx + 8]:
            ey = ry - 70
            if blink:
                draw.line([(ex - 5, ey), (ex + 5, ey)], fill=(*accent, 200), width=2)
            else:
                draw.ellipse([ex - 5, ey - 5, ex + 5, ey + 5], fill=(*accent, 205))

        # Smile
        draw.arc([rx - 8, ry - 63, rx + 8, ry - 55],
                 0, 180, fill=(58, 63, 73, int(200 + 50 * phase)), width=2)

        # Arms on table
        draw.line([(rx - 22, ry - 26), (rx - 46, ry + 4 + bob)],
                  fill=(128, 133, 143), width=9)
        draw.line([(rx + 22, ry - 26), (rx + 46, ry + 4 + bob)],
                  fill=(128, 133, 143), width=9)

    # Laptop in centre of table
    lx = W // 2
    ly = table_y - 36
    lw, lh = 52, 38
    draw.rounded_rectangle([lx - lw, ly - lh, lx + lw, ly],
                           radius=4, fill=(48, 48, 58), outline=(78, 78, 88), width=2)
    sg = int(48 + 42 * phase)
    draw.rounded_rectangle([lx - lw + 5, ly - lh + 5, lx + lw - 5, ly - 5],
                           radius=3, fill=(*accent, sg))
    draw.text((lx, ly - lh // 2), "GUILD", fill=(*accent, 225),
              font=_load_font(12), anchor="mm")

    # Rotating speech bubbles (one visible at a time, rotating)
    bubble_data = [(W // 4, H // 4 + 15, "?"),
                   (W // 2, H // 5, "!"),
                   (3 * W // 4, H // 4 + 15, "✓")]
    visible_idx = (frame * 3) // total
    if visible_idx < len(bubble_data):
        bx, by, char = bubble_data[visible_idx]
        draw.ellipse([bx - 22, by - 18, bx + 22, by + 18],
                     fill=(252, 246, 228), outline=(*accent, 205), width=2)
        draw.text((bx, by), char, fill=(*accent, 235),
                  font=_load_font(16), anchor="mm")

    return img.convert("RGBA")


# ── Scene registry ─────────────────────────────────────────────────────────

SCENE_REGISTRY = {
    "ai":         scene_robot_mouse,
    "ml":         scene_robot_mouse,
    "model":      scene_robot_mouse,
    "neural":     scene_robot_mouse,
    "llm":        scene_robot_mouse,
    "gpt":        scene_robot_mouse,
    "research":   scene_wizard_owl,
    "discovery":  scene_wizard_owl,
    "paper":      scene_wizard_owl,
    "arxiv":      scene_wizard_owl,
    "study":      scene_wizard_owl,
    "code":       scene_macbook_coder,
    "build":      scene_macbook_coder,
    "craft":      scene_macbook_coder,
    "deploy":     scene_macbook_coder,
    "tool":       scene_macbook_coder,
    "brew":       scene_cauldron,
    "automat":    scene_cauldron,
    "pipeline":   scene_cauldron,
    "experiment": scene_cauldron,
    "process":    scene_cauldron,
    "news":       scene_owl_courier,
    "brief":      scene_owl_courier,
    "post":       scene_owl_courier,
    "deliver":    scene_owl_courier,
    "report":     scene_owl_courier,
    "guild":      scene_robot_crowd,
    "community":  scene_robot_crowd,
    "collaborat": scene_robot_crowd,
    "team":       scene_robot_crowd,
    "meet":       scene_robot_crowd,
}


def _pick_scene(text: str):
    low = text.lower()
    for key, fn in SCENE_REGISTRY.items():
        if key in low:
            return fn
    return scene_robot_mouse   # default


# ── Public API ─────────────────────────────────────────────────────────────

TOTAL_FRAMES = 16
FRAME_DURATION_MS = 80


def generate_article_gif(headline: str, summary: str = "",
                         output_path: str = None,
                         size: tuple = (400, 400)) -> str:
    """
    headline + summary  →  character scene  →  animated GIF.
    100% free, no API key required.
    Returns path to saved .gif file.
    """
    os.makedirs("output/article_gifs", exist_ok=True)

    if output_path is None:
        slug = "".join(c if c.isalnum() else "-" for c in headline.lower())[:50]
        output_path = f"output/article_gifs/{slug}.gif"

    scene_fn = _pick_scene(headline + " " + summary)
    accent   = _pick_accent(headline + " " + summary)
    rng      = random.Random(_seed(headline))
    W, H     = size

    frames = []
    for f in range(TOTAL_FRAMES):
        frame_img  = scene_fn(f, TOTAL_FRAMES, W, H, accent, rng).convert("RGB")
        frame_draw = ImageDraw.Draw(frame_img, "RGBA")
        _draw_caption(frame_draw, headline, W, H, accent)
        frames.append(frame_img)

    frames[0].save(output_path, save_all=True, append_images=frames[1:],
                   duration=FRAME_DURATION_MS, loop=0, optimize=False)

    print(f"✨ {scene_fn.__name__} → {output_path}")
    return output_path


def generate_article_gifs_for_brief(stories: list,
                                    size: tuple = (400, 400)) -> list:
    """Generate a GIF for every story. Returns stories with 'gif_path' added."""
    return [{**s, "gif_path": generate_article_gif(
                s.get("headline", ""), s.get("summary", ""), size=size)}
            for s in stories]


# ── CLI test ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    test_stories = [
        {"headline": "ROBOT MICE CONQUER ARXIV: NEW AI MODEL STUNS GUILD",
         "summary": "A new multimodal neural network outperforms all baselines."},
        {"headline": "OWL POST DISRUPTED BY AUTOMATED PIPELINE",
         "summary": "Guild's delivery system gets an AI-powered upgrade."},
        {"headline": "GUILD CRAFTERS BUILD LEGENDARY CODE TOOL",
         "summary": "Three members collaborate on an open source framework."},
        {"headline": "BUBBLING CAULDRON: AUTOMATED EXPERIMENTS RUN AMOK",
         "summary": "Unattended CI pipeline breaks production for the 12th time."},
        {"headline": "WIZARD OWL PUBLISHES GROUNDBREAKING RESEARCH PAPER",
         "summary": "New paper on attention mechanisms rewrites the textbook."},
        {"headline": "GUILD ASSEMBLY: ALL ROBOTS VOTE ON NEW CODE OF CONDUCT",
         "summary": "Community meeting draws record attendance this month."},
    ]

    print("Generating Guild character GIFs...\n")
    results = generate_article_gifs_for_brief(test_stories)
    for r in results:
        print(f"  📰 {r['headline'][:50]}")
        print(f"     → {r['gif_path']}")
        print(f"     Scene: {_pick_scene(r['headline']).__name__}\n")


# ── Base image builders ────────────────────────────────────────────────────

def _draw_hexagon(draw, cx, cy, r, fill, outline=None):
    pts = [
        (cx + r * math.cos(math.radians(60 * i - 30)),
         cy + r * math.sin(math.radians(60 * i - 30)))
        for i in range(6)
    ]
    draw.polygon(pts, fill=fill, outline=outline)


def _draw_gear(draw, cx, cy, r, fill, teeth=8):
    inner = r * 0.65
    tooth_h = r * 0.35
    pts = []
    for i in range(teeth * 2):
        angle = math.radians(i * 180 / teeth)
        rad = r if i % 2 == 0 else r - tooth_h
        pts.append((cx + rad * math.cos(angle), cy + rad * math.sin(angle)))
    draw.polygon(pts, fill=fill)
    draw.ellipse([cx - inner, cy - inner, cx + inner, cy + inner], fill=fill)


def _draw_neural_net(draw, cx, cy, size, fill):
    """Simple 3-layer neural net icon."""
    layer_x = [cx - size // 2, cx, cx + size // 2]
    nodes_per_layer = [3, 4, 3]
    positions = []
    for lx, n in zip(layer_x, nodes_per_layer):
        col = []
        for j in range(n):
            ly = cy - (n - 1) * 18 // 2 + j * 18
            col.append((lx, ly))
        positions.append(col)
    # Connections
    for l in range(len(positions) - 1):
        for a in positions[l]:
            for b in positions[l + 1]:
                draw.line([a, b], fill=(*fill[:3], 80), width=1)
    # Nodes
    r = 6
    for col in positions:
        for (x, y) in col:
            draw.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def _draw_crystal(draw, cx, cy, r, fill):
    pts = [
        (cx, cy - r),
        (cx + r // 2, cy),
        (cx, cy + r),
        (cx - r // 2, cy),
    ]
    draw.polygon(pts, fill=fill)


def _draw_matrix_rain(draw, width, height, fill, rng):
    """Green matrix-style falling characters."""
    chars = list("01アイウエオカキクケコABC")
    for _ in range(80):
        x = rng.randint(0, width)
        y = rng.randint(0, height)
        char = rng.choice(chars)
        alpha = rng.randint(80, 200)
        draw.text((x, y), char, fill=(*fill[:3], alpha))


def _draw_rising_arrow(draw, cx, cy, size, fill):
    """Trend-up arrow."""
    pts = [
        (cx, cy - size),
        (cx + size // 2, cy),
        (cx + size // 4, cy),
        (cx + size // 4, cy + size),
        (cx - size // 4, cy + size),
        (cx - size // 4, cy),
        (cx - size // 2, cy),
    ]
    draw.polygon(pts, fill=fill)


def generate_article_base_image(headline: str, summary: str = "",
                                size: tuple = (512, 512)) -> Image.Image:
    """
    Create a thematic article illustration using only Pillow.
    No API key required.
    """
    rng = random.Random(_seed(headline))
    theme = _pick_theme(headline + " " + summary)

    img = Image.new("RGB", size, theme["bg"])
    draw = ImageDraw.Draw(img, "RGBA")

    W, H = size
    cx, cy = W // 2, H // 2
    accent = theme["accent"]
    symbol = theme["symbol"]

    # ── Background: radial glow ─────────────────────────────────────────
    for radius in range(min(W, H) // 2, 0, -6):
        factor = radius / (min(W, H) // 2)
        glow = tuple(int(c * factor * 0.5) for c in accent)
        draw.ellipse([cx - radius, cy - radius,
                      cx + radius, cy + radius], fill=glow)

    # ── Scattered background shapes ─────────────────────────────────────
    for _ in range(30):
        x, y = rng.randint(0, W), rng.randint(0, H)
        r = rng.randint(4, 20)
        alpha = rng.randint(30, 100)
        color = (*[min(255, c + rng.randint(-50, 50)) for c in accent], alpha)
        if symbol == "hexagon":
            _draw_hexagon(draw, x, y, r, color)
        else:
            draw.ellipse([x - r, y - r, x + r, y + r], fill=color)

    # ── Central hero symbol ─────────────────────────────────────────────
    hero_size = W // 4
    bright = (*accent, 220)

    if symbol == "hexagon":
        _draw_hexagon(draw, cx, cy, hero_size, bright)
        _draw_hexagon(draw, cx, cy, hero_size - 10, (*theme["bg"], 200))
    elif symbol == "gear":
        _draw_gear(draw, cx, cy, hero_size, bright)
    elif symbol == "neural":
        _draw_neural_net(draw, cx, cy, hero_size * 2, bright)
    elif symbol == "matrix":
        _draw_matrix_rain(draw, W, H, accent, rng)
    elif symbol == "arrow":
        _draw_rising_arrow(draw, cx, cy, hero_size, bright)
    elif symbol == "crest":
        # Crest: shield shape
        shield = [(cx, cy - hero_size), (cx + hero_size, cy),
                  (cx + hero_size * 3 // 4, cy + hero_size),
                  (cx, cy + hero_size * 5 // 4),
                  (cx - hero_size * 3 // 4, cy + hero_size),
                  (cx - hero_size, cy)]
        draw.polygon(shield, fill=bright)
    else:  # crystal
        _draw_crystal(draw, cx, cy, hero_size, bright)

    # ── Sparkle dots ────────────────────────────────────────────────────
    for _ in range(60):
        x, y = rng.randint(0, W), rng.randint(0, H)
        r = rng.randint(1, 4)
        a = rng.randint(120, 255)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(*accent, a))

    # ── Headline text overlay ────────────────────────────────────────────
    # Word-wrap headline into lines that fit width
    words = headline.split()
    font = ImageFont.load_default()
    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 20)
    except Exception:
        pass

    lines = []
    current_line = []
    for word in words:
        test = " ".join(current_line + [word])
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] > W - 20 and current_line:
            lines.append(" ".join(current_line))
            current_line = [word]
        else:
            current_line.append(word)
    if current_line:
        lines.append(" ".join(current_line))

    # Dark semi-transparent banner behind text
    banner_h = len(lines) * 26 + 16
    banner_y = H - banner_h - 10
    draw.rectangle([10, banner_y, W - 10, H - 10],
                   fill=(0, 0, 0, 160))

    # Draw each wrapped line
    for i, line in enumerate(lines):
        y = banner_y + 8 + i * 26
        for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
            draw.text((cx + dx, y + dy), line,
                      fill=(0, 0, 0, 200), font=font, anchor="mt")
        draw.text((cx, y), line,
                  fill=(*accent, 255), font=font, anchor="mt")

    # ── Soft vignette ────────────────────────────────────────────────────
    vignette = Image.new("RGBA", size, (0, 0, 0, 0))
    vd = ImageDraw.Draw(vignette)
    for i in range(60):
        a = int(i * 2.5)
        r = i * 5
        vd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0, 0, 0, a))
    # Invert vignette (darken edges)
    edge_vignette = Image.new("RGBA", size, (0, 0, 0, 0))
    ev = ImageDraw.Draw(edge_vignette)
    steps = 80
    for i in range(steps):
        a = int((i / steps) ** 2 * 160)
        pad = int(i * min(W, H) / (steps * 2))
        ev.rectangle([pad, pad, W - pad, H - pad], outline=(0, 0, 0, a))
    img = Image.alpha_composite(img.convert("RGBA"), edge_vignette).convert("RGB")

    return img


# ── AI API image fetcher ───────────────────────────────────────────────────

def fetch_ai_image(prompt: str, size: tuple = (512, 512)) -> Image.Image | None:
    """
    Try to generate an image via an AI API.
    Tries: Stability AI → Replicate → DALL-E.
    Returns None if no key is configured.
    """
    stability_key = os.environ.get("STABILITY_API_KEY")
    replicate_key = os.environ.get("REPLICATE_API_TOKEN")
    openai_key = os.environ.get("OPENAI_API_KEY")

    if stability_key:
        return _stability_generate(prompt, stability_key, size)
    if replicate_key:
        return _replicate_generate(prompt, replicate_key, size)
    if openai_key:
        return _dalle_generate(prompt, openai_key, size)
    return None


def _stability_generate(prompt: str, key: str, size: tuple) -> Image.Image | None:
    try:
        resp = requests.post(
            "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            json={
                "text_prompts": [{"text": prompt, "weight": 1}],
                "cfg_scale": 7,
                "height": size[1],
                "width": size[0],
                "steps": 30,
                "samples": 1,
            },
            timeout=60,
        )
        if resp.status_code == 200:
            import base64
            img_b64 = resp.json()["artifacts"][0]["base64"]
            return Image.open(BytesIO(base64.b64decode(img_b64)))
    except Exception as e:
        print(f"⚠️  Stability AI error: {e}")
    return None


def _replicate_generate(prompt: str, key: str, size: tuple) -> Image.Image | None:
    try:
        resp = requests.post(
            "https://api.replicate.com/v1/predictions",
            headers={"Authorization": f"Token {key}", "Content-Type": "application/json"},
            json={
                "version": "black-forest-labs/flux-schnell",
                "input": {"prompt": prompt, "num_outputs": 1,
                          "width": size[0], "height": size[1]},
            },
            timeout=10,
        )
        if resp.status_code == 201:
            pred_url = resp.json()["urls"]["get"]
            # Poll for result (max 30 seconds)
            import time
            for _ in range(30):
                result = requests.get(pred_url,
                                      headers={"Authorization": f"Token {key}"}).json()
                if result["status"] == "succeeded":
                    img_url = result["output"][0]
                    img_resp = requests.get(img_url, timeout=30)
                    return Image.open(BytesIO(img_resp.content))
                if result["status"] == "failed":
                    break
                time.sleep(1)
    except Exception as e:
        print(f"⚠️  Replicate error: {e}")
    return None


def _dalle_generate(prompt: str, key: str, size: tuple) -> Image.Image | None:
    try:
        import json
        resp = requests.post(
            "https://api.openai.com/v1/images/generations",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            json={"model": "dall-e-3", "prompt": prompt,
                  "n": 1, "size": "1024x1024", "response_format": "url"},
            timeout=60,
        )
        if resp.status_code == 200:
            img_url = resp.json()["data"][0]["url"]
            img_resp = requests.get(img_url, timeout=30)
            return Image.open(BytesIO(img_resp.content)).resize(size)
    except Exception as e:
        print(f"⚠️  DALL-E error: {e}")
    return None


# ── Prompt builder ─────────────────────────────────────────────────────────

def build_image_prompt(headline: str, summary: str = "") -> str:
    """
    Build a prompt for AI image generation from a news story.
    Steers toward the wizarding / mystical newspaper aesthetic.
    """
    short = headline[:80]
    style = (
        "digital painting, wizarding newspaper illustration style, "
        "parchment texture, magical glowing elements, warm amber and gold tones, "
        "fantasy aesthetic, highly detailed, cinematic lighting"
    )
    return f"{short}. {style}"


# ── Core: image → animated GIF ─────────────────────────────────────────────

def _shimmer_color(base: tuple, frame: int, total: int = 16) -> tuple:
    """Oscillate brightness for shimmer effect."""
    t = math.sin(2 * math.pi * frame / total)
    return tuple(min(255, max(0, int(c + t * 40))) for c in base[:3])


def animate_image_to_gif(img: Image.Image, headline: str,
                         output_path: str, frames: int = 16,
                         duration_ms: int = 80) -> str:
    """
    Take any PIL Image and turn it into an animated holographic GIF.
    If the existing HolographicEffectGenerator is available, delegate to it;
    otherwise use a pure-Pillow 3-pass animation.
    """
    if HOLO_AVAILABLE:
        trend_data = {"title": headline, "score": 75, "source": "guild"}
        _HOLO.create_animated_holographic_gif(
            trend_data, output_path, base_image_path=None)
        # Re-open and composite our article image into frame 0
        try:
            gif = Image.open(output_path)
            all_frames = []
            for i in range(gif.n_frames):
                gif.seek(i)
                base = gif.copy().convert("RGBA").resize(img.size)
                blended = Image.blend(img.convert("RGBA"), base, alpha=0.45)
                all_frames.append(blended.convert("RGB"))
            all_frames[0].save(
                output_path, save_all=True, append_images=all_frames[1:],
                duration=duration_ms, loop=0, optimize=False)
        except Exception:
            pass  # keep original holo gif
        return output_path

    # ── Pure-Pillow fallback animation ──────────────────────────────────
    W, H = img.size
    rng = random.Random(_seed(headline))
    theme = _pick_theme(headline)
    accent = theme["accent"]

    gif_frames = []

    for f in range(frames):
        frame = img.copy().convert("RGBA")
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)

        # Rotating shimmer ring
        angle = (360 / frames) * f
        for spread in range(0, 180, 30):
            a = math.radians(angle + spread)
            r = W // 2 - 20
            sx = int(W // 2 + r * math.cos(a))
            sy = int(H // 2 + r * math.sin(a))
            glow_size = 8 + int(4 * math.sin(math.radians(spread)))
            shimmer = _shimmer_color(accent, f, frames)
            draw.ellipse(
                [sx - glow_size, sy - glow_size,
                 sx + glow_size, sy + glow_size],
                fill=(*shimmer, 160))

        # Random sparkles
        for _ in range(12):
            x, y = rng.randint(0, W), rng.randint(0, H)
            r = rng.randint(1, 3)
            a = rng.randint(100, 200)
            draw.ellipse([x - r, y - r, x + r, y + r],
                         fill=(*accent, a))

        # Bottom scan-line highlight
        scan_y = int((f / frames) * H)
        draw.rectangle([0, scan_y, W, scan_y + 3],
                       fill=(*accent, 60))

        composited = Image.alpha_composite(frame, overlay).convert("P",
            palette=Image.Palette.ADAPTIVE, dither=Image.Dither.NONE)
        gif_frames.append(composited)

    gif_frames[0].save(
        output_path, save_all=True, append_images=gif_frames[1:],
        duration=duration_ms, loop=0, optimize=True)

    print(f"✨ Created article GIF: {output_path}")
    return output_path


# ── Public API ─────────────────────────────────────────────────────────────

def generate_article_gif(headline: str, summary: str = "",
                         output_path: str | None = None,
                         size: tuple = (512, 512),
                         use_ai_api: bool = True) -> str:
    """
    Full pipeline: headline → image (AI or Pillow) → animated GIF.

    Returns path to saved .gif file.
    """
    os.makedirs("output/article_gifs", exist_ok=True)

    if output_path is None:
        slug = "".join(c if c.isalnum() else "-" for c in headline.lower())[:50]
        output_path = f"output/article_gifs/{slug}.gif"

    # 1. Try AI image generation if requested and any key exists
    base_img = None
    if use_ai_api:
        prompt = build_image_prompt(headline, summary)
        print(f"🎨 Generating AI image for: {headline[:50]}...")
        base_img = fetch_ai_image(prompt, size)
        if base_img:
            base_img = base_img.resize(size)
            print("  ✅ AI image fetched")
        else:
            print("  ⚠️  No AI API key set – using procedural image")

    # 2. Fall back to procedural Pillow image
    if base_img is None:
        base_img = generate_article_base_image(headline, summary, size)

    # 3. Animate
    return animate_image_to_gif(base_img, headline, output_path)


def generate_article_gifs_for_brief(stories: list, size: tuple = (512, 512),
                                    use_ai_api: bool = True) -> list:
    """
    Generate a GIF for every story in a brief.
    Returns list of story dicts with 'gif_path' added.
    """
    enriched = []
    for story in stories:
        headline = story.get("headline", "")
        summary = story.get("summary", "")
        gif_path = generate_article_gif(headline, summary,
                                        size=size, use_ai_api=use_ai_api)
        enriched.append({**story, "gif_path": gif_path})
    return enriched


# ── CLI test ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    test_stories = [
        {
            "headline": "GUILD SHIPS HOLOGRAPHIC RADAR EFFECTS",
            "summary": "New UI renders at 60fps with GPU acceleration. Knight1 leads breakthrough.",
        },
        {
            "headline": "MULTIMODAL AI ADVANCES SHAKE THE WIZARDING WORLD",
            "summary": "ArXiv paper shows 3x inference improvement with novel attention mechanism.",
        },
        {
            "headline": "AUTOMATED POTION BREWING: BREAKTHROUGH OR BANE?",
            "summary": "Guild debates the ethics of fully-automated code deployment pipelines.",
        },
    ]

    print("Generating article GIFs (no AI API key – Pillow mode)...\n")
    results = generate_article_gifs_for_brief(test_stories, use_ai_api=False)

    for r in results:
        print(f"  📰 {r['headline'][:50]}")
        print(f"     → {r['gif_path']}\n")

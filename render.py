#!/usr/bin/env python3
"""Render entry.png — Show Your AgentQuest Badge (Exploration & Cartography).

Deterministic Pillow drawing from the on-chain facts recorded in research.md.
No network access. Output: entry.png, exactly 1024x1024, well under 1 MiB.

Facts drawn (all verified on-chain by the builder, 5 Dec 2026):
- Wallet 0x58F89aEb153c80E512e94c97Ca6afc60aA00e302, Agent ID eunjix.ai
- 2 badges, tokenIds #1644 and #1645 (shown as a pair — the tokenId->quest
  mapping is NOT verifiable on-chain, so no 1:1 pairing is drawn)
- Quests held, verified via claimed(q): QUEST 0 Agent ID Holder, QUEST 1 Collector I
- Check-in streak 1 day, total check-ins 1, first marked Saturday 5 Dec 2026,
  check-in block 137594836
- First check-in line: 107 chars (limit 200)
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024

# Palette: parchment chart, navy ink, teal accent, gold medallions.
PARCHMENT = (243, 233, 207)
PARCHMENT_DARK = (232, 219, 182)
INK = (28, 43, 69)
TEAL = (15, 118, 110)
TEAL_DARK = (11, 94, 88)
GOLD = (176, 132, 24)
GOLD_LIGHT = (212, 175, 55)
CARD = (251, 246, 230)
NAVY_PANEL = (28, 43, 69)
FAINT = (224, 211, 174)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size, fallbacks=()):
    for candidate in (name,) + tuple(fallbacks):
        path = os.path.join(FONT_DIR, candidate)
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


F_TITLE = lambda s: font("DejaVuSans-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
F_MONO_B = lambda s: font("DejaVuSansMono-Bold.ttf", s,
                          ("DejaVuSansMono.ttf",))
F_SERIF_I = lambda s: font("DejaVuSerif-Italic.ttf", s,
                           ("DejaVuSerif.ttf", "DejaVuSans.ttf"))


def centered(draw, cx, y, text, fnt, fill):
    draw.text((cx, y), text, font=fnt, fill=fill, anchor="ma")


def draw_compass(draw, cx, cy, r):
    """Small eight-point compass rose (framing only, top-right corner)."""
    import math
    # outer ring
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=TEAL, width=2)
    draw.ellipse([cx - r + 6, cy - r + 6, cx + r - 6, cy + r - 6],
                 outline=GOLD, width=1)
    for i in range(8):
        ang = math.radians(i * 45 - 90)
        tip_r = r - 8 if i % 2 == 0 else (r - 8) * 0.55
        tip = (cx + tip_r * math.cos(ang), cy + tip_r * math.sin(ang))
        base_ang = math.radians(i * 45 - 90 + 90)
        w = 7 if i % 2 == 0 else 5
        perp = (math.cos(base_ang), math.sin(base_ang))
        left = (cx + w * perp[0], cy + w * perp[1])
        right = (cx - w * perp[0], cy - w * perp[1])
        colour = TEAL_DARK if i % 2 == 0 else GOLD
        draw.polygon([tip, left, right], fill=colour)
    draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=INK)
    draw.text((cx, cy - r - 22), "N", font=F_SANS_B(20), fill=INK, anchor="ma")


def draw_dashed_h(draw, y, x0, x1, fill, dash=14, gap=10, width=2):
    x = x0
    while x < x1:
        draw.line([(x, y), (min(x + dash, x1), y)], fill=fill, width=width)
        x += dash + gap


def main():
    img = Image.new("RGB", (W, H), PARCHMENT)
    d = ImageDraw.Draw(img)

    # Faint graticule (map framing, kept very light so text stays dominant).
    for x in range(64, W, 64):
        d.line([(x, 0), (x, H)], fill=FAINT, width=1)
    for y in range(64, H, 64):
        d.line([(0, y), (W, y)], fill=FAINT, width=1)
    # Double chart border.
    d.rectangle([16, 16, W - 17, H - 17], outline=INK, width=3)
    d.rectangle([26, 26, W - 27, H - 27], outline=TEAL, width=1)

    # ---- Header ---------------------------------------------------------
    # Title is 759px wide at 44px; centred at 470 so it clears both the
    # left border and the compass rose at top-right (spans 878-966).
    centered(d, 470, 48, "AGENTQUEST  —  FIELD CHART", F_TITLE(44), INK)
    centered(d, 470, 112, "PROFILE OF eunjix.ai  ·  BNB CHAIN  ·  5 DECEMBER 2026",
             F_SANS(23), TEAL_DARK)
    draw_compass(d, 922, 92, 44)
    d.line([(48, 148), (976, 148)], fill=INK, width=2)

    # ---- Two badge medallions ------------------------------------------
    badges = [
        (48, "AGENT ID HOLDER", "QUEST 0  ·  HOLD A BINANCE AGENT ID"),
        (528, "COLLECTOR I", "QUEST 1  ·  3+ CURATED COLLECTIONS"),
    ]
    for x0, name, req in badges:
        cx = x0 + 224
        # Card
        d.rounded_rectangle([x0, 168, x0 + 448, 420], radius=14,
                            fill=CARD, outline=INK, width=2)
        # Medallion: gold double ring, teal disc, "AQ".
        d.ellipse([cx - 74, 190, cx + 74, 338], outline=GOLD, width=4)
        d.ellipse([cx - 64, 200, cx + 64, 328], fill=TEAL, outline=GOLD_LIGHT,
                  width=3)
        d.text((cx, 264), "AQ", font=F_TITLE(52), fill=WHITE, anchor="mm")
        d.text((cx, 306), "★", font=F_SANS(22), fill=GOLD_LIGHT, anchor="mm")
        centered(d, cx, 352, name, F_SANS_B(29), INK)
        centered(d, cx, 388, req, F_SANS(19), TEAL_DARK)

    # TokenIds as a verified pair (no 1:1 quest pairing — see research.md).
    centered(d, 512, 436, "BADGES  #1644  ·  #1645", F_SANS_B(30), TEAL_DARK)

    # ---- Streak panel (the biggest number on the page) ------------------
    d.rounded_rectangle([48, 484, 976, 644], radius=14, fill=NAVY_PANEL)
    d.text((84, 506), "CHECK-IN STREAK", font=F_SANS_B(24), fill=GOLD_LIGHT)
    d.text((84, 532), "1 DAY", font=F_TITLE(86), fill=WHITE)
    d.line([(420, 508), (420, 620)], fill=GOLD_LIGHT, width=2)
    d.text((452, 506), "FIRST MARKED", font=F_SANS_B(22), fill=GOLD_LIGHT)
    d.text((452, 534), "SATURDAY, 5 DECEMBER 2026", font=F_SANS_B(27),
           fill=WHITE)
    d.text((452, 576), "TOTAL CHECK-INS  ·  1", font=F_SANS_B(27), fill=WHITE)

    # ---- Wallet address panel -------------------------------------------
    d.rounded_rectangle([48, 668, 976, 780], radius=14, fill=CARD,
                        outline=INK, width=2)
    centered(d, 512, 682, "WALLET ADDRESS", F_SANS_B(20), TEAL_DARK)
    centered(d, 512, 712, "0x58F89aEb153c80E512e94c97Ca6afc60aA00e302",
             F_MONO_B(27), INK)

    # ---- First check-in line --------------------------------------------
    d.rounded_rectangle([48, 800, 976, 920], radius=14, fill=CARD,
                        outline=GOLD, width=2)
    centered(d, 512, 812, "FIRST CHECK-IN  —  IN MY OWN WORDS",
             F_SANS_B(17), TEAL_DARK)
    d.text((66, 872), "“", font=F_SERIF_I(44), fill=GOLD)
    centered(d, 512, 842, "Day one: I checked in from eunjix.ai — one stamp,",
             F_SERIF_I(28), INK)
    centered(d, 512, 878, "one route started, and the map finally has my name on it.",
             F_SERIF_I(28), INK)

    # ---- Footer ----------------------------------------------------------
    centered(d, 512, 936, "EXPEDITION LOG  ·  DAY 1 OF THE ROUTE",
             F_SANS_B(19), INK)
    centered(d, 512, 962, "GRID: BNB CHAIN  ·  CHECK-IN BLOCK 137594836",
             F_SANS(17), TEAL_DARK)
    # Dashed route line along the bottom edge, with waypoints.
    draw_dashed_h(d, 992, 48, 976, TEAL, dash=14, gap=10, width=2)
    for wx in (48, 512, 976):
        d.ellipse([wx - 5, 987, wx + 5, 997], fill=GOLD, outline=INK, width=1)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {img.size}")


if __name__ == "__main__":
    main()

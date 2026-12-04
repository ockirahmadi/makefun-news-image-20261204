#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

Build-time only: renders entry.png with PIL from the verified headlines in
STORIES below. The runtime program (main.ts) only copies these bytes.
Run: python3 draw_entry.py  ->  writes entry.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 238)
INK = (17, 17, 17)
RED = (176, 30, 36)
NAVY = (27, 42, 74)
TEAL = (14, 107, 107)
GOLD = (176, 124, 0)
GREY = (90, 86, 78)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)
LIGHT = (238, 233, 220)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def star(draw, cx, cy, r, fill):
    import math
    pts = []
    for i in range(10):
        ang = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy - rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


# ---------------------------------------------------------------- icons
def icon_kyiv(draw, x, y, s):
    # Flat skyline with a red blast star above one roof.
    c = NAVY
    draw.rectangle([x, y + s * 0.45, x + s * 0.22, y + s], fill=c)
    draw.rectangle([x + s * 0.26, y + s * 0.25, x + s * 0.48, y + s], fill=c)
    draw.rectangle([x + s * 0.52, y + s * 0.55, x + s * 0.74, y + s], fill=c)
    draw.rectangle([x + s * 0.78, y + s * 0.35, x + s, y + s], fill=c)
    draw.rectangle([x + s * 0.30, y + s * 0.15, x + s * 0.34, y + s * 0.25], fill=c)
    for wx in (0.05, 0.13, 0.31, 0.39, 0.58, 0.66, 0.83, 0.91):
        draw.rectangle([x + s * wx, y + s * 0.62, x + s * (wx + 0.05), y + s * 0.72],
                       fill=(255, 214, 64))
    star(draw, x + s * 0.62, y + s * 0.18, s * 0.22, RED)


def icon_chip(draw, x, y, s):
    c = TEAL
    draw.rounded_rectangle([x + s * 0.2, y + s * 0.2, x + s * 0.8, y + s * 0.8],
                           radius=s * 0.08, fill=c)
    draw.rectangle([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62],
                   fill=(255, 214, 64))
    for i in range(3):
        for pos in (0.2, 0.8):
            draw.rectangle([x + s * (0.3 + i * 0.2), y + s * (pos - 0.06),
                            x + s * (0.34 + i * 0.2), y + s * (pos + 0.06)], fill=c)
            draw.rectangle([x + s * (pos - 0.06), y + s * (0.3 + i * 0.2),
                            x + s * (pos + 0.06), y + s * (0.34 + i * 0.2)], fill=c)


def icon_thermo(draw, x, y, s):
    c = RED
    draw.rounded_rectangle([x + s * 0.42, y + s * 0.08, x + s * 0.58, y + s * 0.72],
                           radius=s * 0.08, fill=(255, 255, 255), outline=c, width=4)
    draw.ellipse([x + s * 0.30, y + s * 0.62, x + s * 0.70, y + s], fill=c)
    draw.rectangle([x + s * 0.46, y + s * 0.30, x + s * 0.54, y + s * 0.72], fill=c)
    for i, yy in enumerate((0.22, 0.38, 0.54)):
        draw.line([x + s * 0.58, y + s * yy, x + s * 0.72, y + s * yy], fill=c, width=4)


def icon_dome(draw, x, y, s):
    c = GOLD
    draw.pieslice([x + s * 0.25, y + s * 0.05, x + s * 0.75, y + s * 0.65],
                  start=180, end=360, fill=c)
    draw.rectangle([x + s * 0.48, y, x + s * 0.52, y + s * 0.10], fill=c)
    draw.rectangle([x + s * 0.12, y + s * 0.62, x + s * 0.88, y + s * 0.70], fill=c)
    for i in range(5):
        draw.rectangle([x + s * (0.17 + i * 0.15), y + s * 0.70,
                        x + s * (0.23 + i * 0.15), y + s * 0.95], fill=c)
    draw.rectangle([x + s * 0.08, y + s * 0.95, x + s * 0.92, y + s], fill=c)


def icon_coin(draw, x, y, s):
    c = (212, 144, 0)
    draw.ellipse([x, y, x + s, y + s], fill=c)
    draw.ellipse([x + s * 0.08, y + s * 0.08, x + s * 0.92, y + s * 0.92],
                 outline=(255, 255, 255), width=4)
    draw.text((x + s * 0.5, y + s * 0.5), "B", font=font(SANS_B, int(s * 0.52)),
              fill=(255, 255, 255), anchor="mm")


def icon_star(draw, x, y, s):
    star(draw, x + s * 0.5, y + s * 0.5, s * 0.42, (255, 214, 64))
    for sx, sy, r in ((0.88, 0.18, 0.06), (0.9, 0.72, 0.05)):
        star(draw, x + s * sx, y + s * sy, s * r, (255, 255, 255))


# ---------------------------------------------------------------- stories
LEAD = {
    "tag": "UKRAINE  •  WAR",
    "headline": "MISSILE HITS KYIV MALL",
    "body": ("A Russian strike on a shopping centre in Kyiv kills four "
             "people — the third straight day of daytime attacks on the "
             "Ukrainian capital."),
}

GRID = [
    {"tag": "UNITED STATES  •  TECH", "color": TEAL, "icon": icon_chip,
     "headline": "NVIDIA CHIEF GRILLED IN SENATE",
     "body": "Huang admits AI chips reached China, grilled in the Senate over a spy affair."},
    {"tag": "CANADA  •  CLIMATE", "color": RED, "icon": icon_thermo,
     "headline": "CANADA DROPS 2030 CLIMATE TARGET",
     "body": "Carney admits Canada will miss its 2030 goal; yearly checks instead."},
    {"tag": "INDIA  •  POLITICS", "color": GOLD, "icon": icon_dome,
     "headline": "INDIA PASSES WOMEN'S QUOTA BILLS",
     "body": "Bills pass for a third of seats for women; Rajya Sabha votes 177–65."},
    {"tag": "MARKETS  •  CRYPTO", "color": (212, 144, 0), "icon": icon_coin,
     "headline": "BITCOIN TUMBLES 14%",
     "body": "Bitcoin's fall drags the whole crypto market below $2 trillion in a day."},
]

BOTTOM = {
    "tag": "AUSTRALIA  •  POLITICS",
    "headline": "VICTORIA'S NEW ERA: WILSON MINISTRY SWORN IN",
    "body": ("Wilson's cabinet takes office; the Greens become Australia's "
             "first official opposition."),
}

TICKER = ("ALSO:  Strongest El Niño on record to peak in Dec–Jan  •  "
          "M5.5 quake shakes central Turkey")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # margin

    # ---- masthead
    d.line([(0, 6), (W, 6)], fill=INK, width=4)
    d.text((W // 2, 22), "THE WORLD TODAY", font=font(SERIF_B, 84),
           fill=INK, anchor="ma")
    d.line([(mx, 128), (W - mx, 128)], fill=RED, width=5)
    d.text((W // 2, 140), "FRIDAY  •  4 DECEMBER 2026  •  WORLD NEWS IN ONE PAGE",
           font=font(SANS_B, 25), fill=RED, anchor="ma")

    # ---- lead story
    ly, lh = 184, 268
    d.rounded_rectangle([mx, ly, W - mx, ly + lh], radius=10, fill=CARD,
                        outline=BORDER, width=2)
    tx, tw = mx + 28, 560
    d.text((tx, ly + 20), LEAD["tag"], font=font(SANS_B, 22), fill=RED)
    y = ly + 52
    y = draw_lines(d, wrap(d, LEAD["headline"], font(SERIF_B, 54), tw),
                   tx, y, font(SERIF_B, 54), INK, 60)
    y = draw_lines(d, wrap(d, LEAD["body"], font(SANS, 24), tw),
                   tx, y + 8, font(SANS, 24), (51, 51, 51), 31)
    icon_kyiv(d, W - mx - 240, ly + 52, 200)

    # ---- 2x2 grid
    gy, gh, gap = 470, 176, 14
    cw = (W - 2 * mx - gap) // 2
    for i, s in enumerate(GRID):
        cx = mx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (gh + gap)
        d.rounded_rectangle([cx, cy, cx + cw, cy + gh], radius=10, fill=CARD,
                            outline=BORDER, width=2)
        s["icon"](d, cx + cw - 88, cy + 14, 64)
        tx2, tw2 = cx + 22, cw - 118
        d.text((tx2, cy + 12), s["tag"], font=font(SANS_B, 17), fill=s["color"])
        y = draw_lines(d, wrap(d, s["headline"], font(SANS_B, 25), tw2),
                       tx2, cy + 36, font(SANS_B, 25), INK, 29)
        draw_lines(d, wrap(d, s["body"], font(SANS, 18), tw2),
                   tx2, y + 6, font(SANS, 18), (51, 51, 51), 23)

    # ---- bottom story
    by, bh = 848, 84
    d.rounded_rectangle([mx, by, W - mx, by + bh], radius=10, fill=NAVY)
    icon_star(d, mx + 12, by + 8, 68)
    d.text((mx + 100, by + 10), BOTTOM["tag"], font=font(SANS_B, 17),
           fill=(255, 214, 64))
    d.text((mx + 100, by + 32), BOTTOM["headline"], font=font(SANS_B, 25),
           fill=(255, 255, 255))
    d.text((mx + 100, by + 61), BOTTOM["body"], font=font(SANS, 18),
           fill=(214, 220, 232))

    # ---- ticker + footer
    ty = 940
    d.rectangle([0, ty, W, ty + 42], fill=INK)
    d.text((W // 2, ty + 21), TICKER, font=font(SANS_B, 19),
           fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, 996), "Drawn from the morning editions of 4 December 2026  •  Sources: BBC, Reuters, AP, CBC, The Hindu, ABC",
           font=font(SANS, 15), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

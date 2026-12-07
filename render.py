#!/usr/bin/env python3
"""render.py -- draw entry.png for make.fun news-image-20261206 (build-time only).

A flat-illustration newspaper digest of Sunday 6 December 2026: one hero
story plus six more, on a single 1024x1024 page.

Deterministic: every coordinate and every word is hard-coded; no clock, no
randomness, no network, no input files. Running it twice produces the same
bytes. Requires Pillow, which is present on the build machine only; the
graded program (main.py) is standard library only and just copies the
committed entry.png.

    python3 render.py   # writes entry.png beside this file
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (246, 241, 229)
INK = (27, 27, 27)
NAVY = (22, 35, 63)
NAVY_LT = (38, 56, 92)
RED = (179, 38, 30)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
GREY = (90, 86, 76)
CARD = (255, 255, 255)
SKY = (214, 231, 242)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, x, y, lines, fnt, fill, leading):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centre(d, cx, y, text, fnt, fill):
    d.text((cx - fnt.getlength(text) / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- scenes
# Each scene draws a small flat illustration inside the given box.

def scene_hero(d, x0, y0, x1, y1):
    """Fort Hood at dawn: sky, low sun, flag at half-staff, base gate."""
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    d.ellipse([x1 - 92, y0 + 18, x1 - 28, y0 + 82], fill=GOLD)
    d.rectangle([x0, y1 - 74, x1, y1], fill=(112, 128, 110))
    d.rectangle([x0, y1 - 74, x1, y1 - 66], fill=(140, 154, 134))
    # gate posts and bar
    d.rectangle([x0 + 28, y1 - 190, x0 + 46, y1 - 74], fill=NAVY)
    d.rectangle([x1 - 46, y1 - 190, x1 - 28, y1 - 74], fill=NAVY)
    d.rectangle([x0 + 28, y1 - 196, x1 - 28, y1 - 180], fill=NAVY)
    # flag pole, flag flown at half-staff
    px = x0 + 96
    d.rectangle([px, y0 + 34, px + 5, y1 - 74], fill=INK)
    d.ellipse([px - 2, y0 + 28, px + 7, y0 + 37], fill=GOLD)
    fx, fy = px + 5, y0 + 52
    d.rectangle([fx, fy, fx + 74, fy + 34], fill=(178, 34, 34))
    for i in range(4):
        d.rectangle([fx, fy + i * 9, fx + 74, fy + i * 9 + 4], fill=WHITE)
    d.rectangle([fx, fy, fx + 30, fy + 18], fill=(30, 58, 110))
    # three small stars
    for sx, sy in ((fx + 7, fy + 4), (fx + 18, fy + 9), (fx + 7, fy + 12)):
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=WHITE)


def scene_tunnel(d, x0, y0, x1, y1):
    """Expressway tunnel mouth with a fire inside."""
    d.rectangle([x0, y0, x1, y1], fill=(233, 226, 205))
    d.pieslice([x0 + 14, y0 + 4, x1 - 14, y1 + 26], 180, 360, fill=(52, 52, 52))
    d.rectangle([x0 + 14, (y0 + y1) // 2, x1 - 14, y1], fill=(52, 52, 52))
    cx = (x0 + x1) // 2
    flame = [(cx - 26, y1 - 6), (cx - 12, y1 - 34), (cx - 4, y1 - 18),
             (cx + 4, y1 - 44), (cx + 12, y1 - 22), (cx + 26, y1 - 6)]
    d.polygon(flame, fill=(230, 126, 34))
    d.polygon([(cx - 12, y1 - 6), (cx - 4, y1 - 24), (cx + 3, y1 - 12),
               (cx + 10, y1 - 6)], fill=(241, 196, 15))
    for sx, sy, r in ((x0 + 30, y0 + 12, 7), (x1 - 38, y0 + 18, 5),
                      (x0 + 52, y0 + 26, 4)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(160, 160, 160))


def scene_mine(d, x0, y0, x1, y1):
    """Rocky ridge with a mine entrance."""
    d.rectangle([x0, y0, x1, y1], fill=(232, 222, 198))
    d.polygon([(x0, y1), (x0 + 60, y0 + 16), (x0 + 130, y1)], fill=(141, 110, 74))
    d.polygon([(x0 + 90, y1), (x0 + 170, y0 + 4), (x1, y1)], fill=(120, 92, 60))
    d.polygon([(x0 + 150, y1), (x0 + 210, y0 + 26), (x1, y1)], fill=(141, 110, 74))
    d.ellipse([x1 - 40, y0 + 8, x1 - 14, y0 + 34], fill=GOLD)
    ex0, ey0 = x0 + 96, y1 - 44
    d.pieslice([ex0, ey0, ex0 + 52, ey0 + 44], 180, 360, fill=(40, 36, 30))
    d.rectangle([ex0, ey0 + 22, ex0 + 52, y1], fill=(40, 36, 30))
    d.rectangle([x0 + 30, y1 - 10, x0 + 60, y1 - 4], fill=(90, 72, 48))
    d.rectangle([x0 + 66, y1 - 10, x0 + 96, y1 - 4], fill=(90, 72, 48))


def scene_missile(d, x0, y0, x1, y1):
    """Night sky, an intercepted missile, a shield arc over a city."""
    d.rectangle([x0, y0, x1, y1], fill=(24, 34, 58))
    for sx, sy in ((x0 + 20, y0 + 12), (x0 + 70, y0 + 26), (x1 - 30, y0 + 10),
                   (x1 - 70, y0 + 30), (x0 + 120, y0 + 8)):
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=WHITE)
    d.ellipse([x1 - 44, y0 + 8, x1 - 16, y0 + 36], fill=(226, 226, 210))
    # missile streaking down, breaking apart
    d.line([x0 + 30, y0 + 8, x0 + 78, y0 + 46], fill=(230, 126, 34), width=4)
    d.polygon([(x0 + 78, y0 + 46), (x0 + 70, y0 + 56), (x0 + 88, y0 + 54)],
              fill=(200, 200, 200))
    d.ellipse([x0 + 66, y0 + 52, x0 + 76, y0 + 62], fill=(241, 196, 15))
    # shield dome over rooftops
    d.arc([x0 + 30, y1 - 66, x1 - 30, y1 + 30], 180, 360, fill=GOLD, width=4)
    for bx in (x0 + 22, x0 + 62, x0 + 102, x0 + 142, x0 + 182):
        d.rectangle([bx, y1 - 26, bx + 30, y1], fill=(52, 68, 96))
        d.rectangle([bx + 10, y1 - 34, bx + 20, y1 - 26], fill=(52, 68, 96))


def scene_podium(d, x0, y0, x1, y1):
    """White House podium with microphone and flag stripes."""
    d.rectangle([x0, y0, x1, y1], fill=(226, 232, 240))
    for i in range(4):
        d.rectangle([x0, y0 + i * 14, x1, y0 + i * 14 + 7], fill=(178, 34, 34))
    d.rectangle([x0, y0, x0 + 62, y0 + 56], fill=(30, 58, 110))
    for sx, sy in ((x0 + 10, y0 + 8), (x0 + 26, y0 + 20), (x0 + 42, y0 + 8),
                   (x0 + 10, y0 + 32), (x0 + 26, y0 + 44), (x0 + 42, y0 + 32)):
        d.ellipse([sx, sy, sx + 4, sy + 4], fill=WHITE)
    cx = (x0 + x1) // 2
    d.polygon([(cx - 66, y1), (cx - 56, y0 + 46), (cx + 56, y0 + 46),
               (cx + 66, y1)], fill=NAVY)
    d.rectangle([cx - 70, y0 + 42, cx + 70, y0 + 52], fill=(120, 96, 52))
    d.line([cx - 14, y0 + 50, cx - 8, y0 + 30], fill=INK, width=3)
    d.ellipse([cx - 14, y0 + 20, cx - 2, y0 + 32], fill=INK)
    d.line([cx + 14, y0 + 50, cx + 8, y0 + 30], fill=INK, width=3)
    d.ellipse([cx + 2, y0 + 20, cx + 14, y0 + 32], fill=INK)


def scene_ukraine(d, x0, y0, x1, y1):
    """Blue and yellow bands, a damaged building silhouette, a dove."""
    d.rectangle([x0, y0, x1, (y0 + y1) // 2 + 8], fill=(37, 99, 235))
    d.rectangle([x0, (y0 + y1) // 2 + 8, x1, y1], fill=(241, 196, 15))
    d.ellipse([x1 - 46, y0 + 10, x1 - 16, y0 + 40], fill=(255, 255, 255))
    bx, by = x0 + 24, y1 - 62
    d.rectangle([bx, by, bx + 66, y1], fill=(52, 52, 52))
    d.polygon([(bx, by), (bx + 18, by - 16), (bx + 40, by), (bx + 52, by - 10),
               (bx + 66, by)], fill=(52, 52, 52))
    for wy in (by + 12, by + 30):
        for wx in (bx + 10, bx + 30, bx + 50):
            d.rectangle([wx, wy, wx + 8, wy + 8], fill=(241, 196, 15))
    # dove
    dx, dy = x0 + 128, y0 + 26
    d.ellipse([dx, dy, dx + 26, dy + 12], fill=WHITE)
    d.ellipse([dx + 20, dy - 6, dx + 30, dy + 4], fill=WHITE)
    d.polygon([(dx + 26, dy + 4), (dx + 40, dy + 2), (dx + 26, dy + 12)],
              fill=WHITE)


def scene_market(d, x0, y0, x1, y1):
    """Candlestick chart climbing past a clock that never stops."""
    d.rectangle([x0, y0, x1, y1], fill=(232, 240, 232))
    d.line([x0 + 16, y1 - 18, x1 - 16, y1 - 18], fill=INK, width=2)
    bars = [(34, 46, 12, 1), (66, 38, 14, 0), (100, 52, 12, 1),
            (134, 30, 14, 0), (168, 42, 12, 0), (200, 24, 14, 0)]
    for bx, top, bh, down in bars:
        col = (179, 38, 30) if down else (21, 128, 61)
        d.line([x0 + bx + 6, y0 + top - 8, x0 + bx + 6, y0 + top + bh + 8],
               fill=INK, width=2)
        d.rectangle([x0 + bx, y0 + top, x0 + bx + 12, y0 + top + bh], fill=col)
    d.line([x0 + 20, y0 + 62, x1 - 60, y0 + 22], fill=GOLD, width=3)
    cx, cy, r = x1 - 34, y0 + 30, 20
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=INK, width=2)
    d.line([cx, cy, cx, cy - 12], fill=INK, width=2)
    d.line([cx, cy, cx + 9, cy + 4], fill=INK, width=2)


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=GOLD)
    centre(d, W // 2, 16, "THE WORLD IN ONE DAY",
           font(SERIF_B, 58), WHITE)
    centre(d, W // 2, 88, "SUNDAY  6  DECEMBER  2026    ·    SEVEN STORIES    ·    ONE PAGE",
           font(SANS_B, 17), (201, 162, 39))

    # ---- hero ----------------------------------------------------------
    hx0, hy0, hx1, hy1 = 24, 138, 1000, 470
    d.rectangle([hx0, hy0, hx1, hy1], fill=CARD, outline=NAVY, width=2)
    d.text((hx0 + 24, hy0 + 16), "THE TOP STORY  —  FORT HOOD, TEXAS",
           font=font(SANS_B, 17), fill=RED)
    d.text((hx0 + 24, hy0 + 44), "FIRING SQUAD", font=font(SERIF_B, 52), fill=INK)
    d.text((hx0 + 24, hy0 + 102), "AT FORT HOOD", font=font(SERIF_B, 52), fill=INK)
    deck = ("The Army executes Nidal Hasan, 17 years after "
            "the 2009 rampage in which he killed 13 people.")
    y = draw_lines(d, hx0 + 24, hy0 + 176, wrap(deck, font(SANS, 22), 540),
                   font(SANS, 22), INK, 30)
    detail = ("Pronounced dead at 1:17 p.m. CT on Saturday, less than "
              "an hour after the Supreme Court refused a final stay.")
    draw_lines(d, hx0 + 24, y + 10, wrap(detail, font(SANS, 17), 540),
               font(SANS, 17), GREY, 24)
    scene_hero(d, 640, hy0 + 14, hx1 - 14, hy1 - 14)

    # ---- section divider ----------------------------------------------
    d.text((24, 486), "THE DAY IN BRIEF", font=font(SANS_B, 16), fill=NAVY)
    d.line([190, 496, 1000, 496], fill=GOLD, width=2)

    # ---- six story cards ----------------------------------------------
    cards = [
        ("CHINA", "26 KILLED IN TUNNEL FIRE",
         "A truck blaze traps a bus in Fujian's Jikeng Tunnel; "
         "most of the dead were passengers.", (179, 38, 30), scene_tunnel),
        ("PAKISTAN", "8 HOSTAGES KILLED AT GOLD MINE",
         "Militants seize Barrick's Reko Diq mine; troops kill all "
         "seven gunmen and free the rest.", (15, 118, 110), scene_mine),
        ("MIDDLE EAST", "RIYADH UNDER FIRE",
         "Houthi missile at Riyadh intercepted; the Saudi-led "
         "coalition launches a \u201cdecisive\u201d reply.", (180, 83, 9), scene_missile),
        ("WASHINGTON", "WALTZ TO TAKE THE PODIUM",
         "Trump names UN envoy Mike Waltz his press secretary, "
         "starting 1 January 2027.", (30, 58, 95), scene_podium),
        ("UKRAINE WAR", "600,000 RUSSIAN DEAD, MI6 SAYS",
         "Spy chief Blaise Metreweli gives the toll at Doha; "
         "50,000 killed or wounded a month.", (37, 99, 235), scene_ukraine),
        ("MARKETS", "WALL ST NEVER SLEEPS",
         "US stocks start trading 23 hours a day tonight, "
         "9 p.m. ET Sunday to 8 p.m. Friday.", (21, 128, 61), scene_market),
    ]
    cw, ch, gap = 317, 218, 12
    for i, (kicker, head, deck, colour, scene) in enumerate(cards):
        cx0 = 24 + (i % 3) * (cw + gap)
        cy0 = 516 + (i // 3) * (ch + gap)
        cx1, cy1 = cx0 + cw, cy0 + ch
        d.rectangle([cx0, cy0, cx1, cy1], fill=CARD, outline=(200, 194, 178), width=1)
        d.rectangle([cx0, cy0, cx1, cy0 + 6], fill=colour)
        scene(d, cx0 + 10, cy0 + 14, cx1 - 10, cy0 + 76)
        d.text((cx0 + 12, cy0 + 84), kicker, font=font(SANS_B, 14), fill=colour)
        y = draw_lines(d, cx0 + 12, cy0 + 106,
                       wrap(head, font(SANS_B, 21), cw - 24),
                       font(SANS_B, 21), INK, 25)
        draw_lines(d, cx0 + 12, y + 4, wrap(deck, font(SANS, 15), cw - 24),
                   font(SANS, 15), (60, 58, 52), 19)

    # ---- footer --------------------------------------------------------
    centre(d, W // 2, 976,
           "Stories as reported 5\u20136 December 2026  ·  Sources: CNN \u00b7 Reuters \u00b7 AP \u00b7 CCTV \u00b7 WSJ",
           font(SANS, 14), GREY)
    return img


if __name__ == "__main__":
    build().save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")

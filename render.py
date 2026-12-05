#!/usr/bin/env python3
"""Render entry.png: THE SATURDAY WORLD, Saturday 5 December 2026.

Draws the whole front page with PIL only: masthead, SATURDAY IN NUMBERS
stat strip, one lead illustrated story, twelve illustrated cards (each
with a WHY IT MATTERS line and a status chip), a schematic world map
with numbered pins, a two-column IN BRIEF digest, a DATE CHECK box and
a status legend. Deterministic: same bytes every run, no network,
no clock, no randomness.

Illustration boxes are 92x80 inside the cards (lead chart 258x78);
every draw_* function stays inside its box so art never collides
with headlines, detail or the WHY line.
"""
import hashlib
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
TEAL = (14, 90, 96)
AMBER = (176, 118, 16)
ORANGE = (190, 90, 20)
NAVY = (40, 60, 120)
SLATE = (84, 96, 110)
PANEL = (255, 255, 255)
SKY = (205, 226, 238)
SEA = (64, 110, 148)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

CHIP_FILL = {"CONFIRMED": RED, "OFFICIAL": TEAL, "REPORTED": AMBER,
             "CLAIM": ORANGE, "TODAY": NAVY}


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def tag(draw, x, y, text, fill=RED, size=11):
    f = font(SANS_B, size)
    w = draw.textlength(text, font=f) + 10
    draw.rounded_rectangle([x, y, x + w, y + size + 6], radius=3, fill=fill)
    draw.text((x + 5, y + 2), text, font=f, fill=(255, 255, 255))
    return w


def draw_chart(d, x0, y0, x1, y1):
    """Bitcoin plunge chart inside a 258x78 box: dashed $50k line, red fall."""
    d.rectangle([x0, y0, x1, y1], fill=(255, 250, 240), outline=INK, width=2)
    d.text((x0 + 8, y0 + 4), "-18.5% IN A WEEK", font=font(SANS_B, 11),
           fill=INK)
    d.line([(x0 + 8, y0 + 26), (x1 - 8, y0 + 26)], fill=RED, width=2)
    for xx in range(x0 + 8, x1 - 8, 12):
        d.line([(xx, y0 + 26), (xx + 6, y0 + 26)], fill=RED, width=2)
    d.text((x0 + 10, y0 + 30), "$50,000", font=font(SANS_B, 11), fill=RED)
    pts = [(x0 + 12, y0 + 14), (x0 + 55, y0 + 18), (x0 + 95, y0 + 16),
           (x0 + 135, y0 + 34), (x0 + 175, y0 + 44), (x0 + 215, y0 + 60),
           (x0 + 246, y0 + 70)]
    d.line(pts, fill=RED, width=4, joint="curve")
    d.ellipse([pts[-1][0] - 5, pts[-1][1] - 5, pts[-1][0] + 5, pts[-1][1] + 5],
              fill=RED)


def draw_jet(d, x0, y0, x1, y1):
    """F-16 over the Strait, inside 92x80: sky, jet, sea, drone boat."""
    d.rectangle([x0, y0, x1, y1], fill=SKY, outline=INK, width=2)
    d.rectangle([x0, y0 + 58, x1, y1], fill=SEA)
    d.arc([x0 + 62, y0 + 4, x0 + 88, y0 + 20], 180, 360,
          fill=(255, 255, 255), width=2)
    d.line([(x0 + 75, y0 + 20), (x0 + 72, y0 + 32)], fill=INK, width=1)
    d.line([(x0 + 75, y0 + 20), (x0 + 78, y0 + 32)], fill=INK, width=1)
    d.polygon([(x0 + 10, y0 + 32), (x0 + 58, y0 + 26), (x0 + 68, y0 + 32),
               (x0 + 58, y0 + 38), (x0 + 22, y0 + 40), (x0 + 14, y0 + 46),
               (x0 + 10, y0 + 36)], fill=(60, 64, 72))
    d.polygon([(x0 + 28, y0 + 30), (x0 + 40, y0 + 16), (x0 + 44, y0 + 30)],
              fill=(60, 64, 72))
    d.polygon([(x0 + 56, y0 + 62), (x0 + 84, y0 + 62), (x0 + 80, y0 + 72),
               (x0 + 60, y0 + 72)], fill=(240, 240, 240), outline=INK)
    d.rectangle([x0 + 66, y0 + 56, x0 + 74, y0 + 62], fill=(240, 240, 240),
                outline=INK)


def draw_mine(d, x0, y0, x1, y1):
    """Reko Diq camp, inside 92x80: mountains, one mine building, fence."""
    d.rectangle([x0, y0, x1, y1], fill=(238, 226, 200), outline=INK, width=2)
    d.polygon([(x0, y1), (x0 + 26, y0 + 14), (x0 + 52, y1)],
              fill=(150, 128, 96))
    d.polygon([(x0 + 40, y1), (x0 + 70, y0 + 8), (x0 + 92, y1)],
              fill=(120, 102, 78))
    d.polygon([(x0 + 64, y0 + 8), (x0 + 70, y0 + 8), (x0 + 67, y0 + 18)],
              fill=(255, 255, 255))
    d.rectangle([x0 + 26, y0 + 48, x0 + 62, y0 + 72], fill=(96, 84, 66),
                outline=INK)
    d.polygon([(x0 + 26, y0 + 48), (x0 + 44, y0 + 38), (x0 + 62, y0 + 48)],
              fill=(70, 60, 46))
    d.line([(x0, y0 + 72), (x1, y0 + 72)], fill=INK, width=2)
    for xx in range(x0 + 6, x1 - 4, 14):
        d.line([(xx, y0 + 72), (xx, y0 + 79)], fill=INK, width=2)


def draw_court(d, x0, y0, x1, y1):
    """Courthouse, inside 92x80: pediment, three columns, gavel."""
    d.rectangle([x0, y0, x1, y1], fill=(226, 232, 238), outline=INK, width=2)
    d.polygon([(x0 + 8, y0 + 20), (x0 + 66, y0 + 20), (x0 + 58, y0 + 8),
               (x0 + 16, y0 + 8)], fill=(70, 78, 90))
    for cx in (x0 + 14, x0 + 32, x0 + 50):
        d.rectangle([cx, y0 + 24, cx + 9, y0 + 64], fill=(250, 250, 250),
                    outline=INK)
    d.rectangle([x0 + 8, y0 + 64, x0 + 66, y0 + 72], fill=(70, 78, 90))
    d.rectangle([x0 + 72, y0 + 34, x0 + 88, y0 + 42], fill=(120, 82, 40),
                outline=INK)
    d.line([(x0 + 80, y0 + 42), (x0 + 80, y0 + 62)], fill=(120, 82, 40),
           width=4)
    d.rectangle([x0 + 70, y0 + 62, x0 + 90, y0 + 68], fill=(120, 82, 40),
                outline=INK)


def draw_gate(d, x0, y0, x1, y1):
    """Fort Hood gate, inside 92x80: fence, clock at 1 p.m., watchtower."""
    d.rectangle([x0, y0, x1, y1], fill=(210, 220, 228), outline=INK, width=2)
    for xx in range(x0 + 6, x1 - 6, 12):
        d.line([(xx, y0 + 22), (xx, y1 - 4)], fill=(60, 64, 72), width=2)
    d.line([(x0, y0 + 22), (x1, y0 + 22)], fill=(60, 64, 72), width=2)
    d.rectangle([x0 + 68, y0 + 6, x0 + 88, y0 + 36], fill=(120, 100, 80),
                outline=INK)
    d.polygon([(x0 + 66, y0 + 6), (x0 + 90, y0 + 6), (x0 + 78, y0 - 2)],
              fill=(90, 74, 58))
    d.ellipse([x0 + 12, y0 + 30, x0 + 44, y0 + 62], fill=(255, 255, 255),
              outline=INK, width=2)
    d.line([(x0 + 28, y0 + 46), (x0 + 28, y0 + 36)], fill=INK, width=2)
    d.line([(x0 + 28, y0 + 46), (x0 + 36, y0 + 46)], fill=INK, width=2)
    d.text((x0 + 8, y0 + 66), "1 P.M. TODAY", font=font(SANS_B, 10), fill=INK)


def draw_mic(d, x0, y0, x1, y1):
    """Jazz microphone and vinyl, inside 92x80."""
    d.rectangle([x0, y0, x1, y1], fill=(28, 28, 34), outline=INK, width=2)
    d.ellipse([x0 + 56, y0 + 8, x0 + 88, y0 + 40], fill=(20, 20, 24),
              outline=(200, 170, 60), width=2)
    d.ellipse([x0 + 66, y0 + 18, x0 + 78, y0 + 30], fill=(200, 170, 60))
    d.ellipse([x0 + 12, y0 + 10, x0 + 44, y0 + 42], fill=(200, 200, 200),
              outline=INK, width=2)
    for yy in range(y0 + 16, y0 + 38, 6):
        d.line([(x0 + 15, yy), (x0 + 41, yy)], fill=(120, 120, 120), width=2)
    d.line([(x0 + 28, y0 + 42), (x0 + 28, y0 + 70)], fill=(200, 200, 200),
           width=4)
    d.text((x0 + 52, y0 + 52), "\u266a \u266b", font=font(SANS_B, 18),
           fill=(200, 170, 60))
    d.text((x0 + 8, y0 + 68), "1947", font=font(SANS_B, 10),
           fill=(255, 255, 255))


def draw_chess(d, x0, y0, x1, y1):
    """Chess board fragment with king, inside 92x80."""
    d.rectangle([x0, y0, x1, y1], fill=(240, 230, 210), outline=INK, width=2)
    sq = 12
    for r in range(5):
        for c in range(5):
            if (r + c) % 2 == 0:
                d.rectangle([x0 + 6 + c * sq, y0 + 6 + r * sq,
                             x0 + 6 + (c + 1) * sq, y0 + 6 + (r + 1) * sq],
                            fill=(60, 52, 44))
    d.ellipse([x0 + 70, y0 + 10, x0 + 88, y0 + 28], fill=(255, 255, 255),
              outline=INK, width=2)
    d.rectangle([x0 + 74, y0 + 28, x0 + 84, y0 + 48], fill=(255, 255, 255),
                outline=INK)
    d.rectangle([x0 + 70, y0 + 48, x0 + 88, y0 + 54], fill=(255, 255, 255),
                outline=INK)
    d.line([(x0 + 79, y0 + 4), (x0 + 79, y0 + 12)], fill=INK, width=2)
    d.line([(x0 + 75, y0 + 8), (x0 + 83, y0 + 8)], fill=INK, width=2)
    d.text((x0 + 8, y0 + 66), "5\u00bd\u20133\u00bd", font=font(SANS_B, 12),
           fill=INK)


def draw_missile(d, x0, y0, x1, y1):
    """Ballistic missile met by an interceptor, inside 92x80."""
    d.rectangle([x0, y0, x1, y1], fill=(24, 28, 44), outline=INK, width=2)
    for sx, sy in ((x0 + 14, y0 + 10), (x0 + 40, y0 + 8), (x0 + 70, y0 + 12)):
        d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
    d.line([(x0 + 8, y0 + 62), (x0 + 44, y0 + 28), (x0 + 72, y0 + 38)],
           fill=(255, 180, 60), width=3)
    d.polygon([(x0 + 68, y0 + 32), (x0 + 82, y0 + 38), (x0 + 72, y0 + 46),
               (x0 + 64, y0 + 40)], fill=(220, 220, 220), outline=INK)
    d.arc([x0 + 52, y0 + 40, x0 + 90, y0 + 74], 270, 90,
          fill=(90, 200, 120), width=3)
    d.text((x0 + 6, y0 + 66), "INTERCEPTED", font=font(SANS_B, 9),
           fill=(90, 200, 120))


def draw_chip(d, x0, y0, x1, y1):
    """AI chip, inside 92x80: green square, pins, circuit traces."""
    d.rectangle([x0, y0, x1, y1], fill=(226, 238, 226), outline=INK, width=2)
    for px in range(x0 + 20, x0 + 84, 12):
        d.line([(px, y0 + 4), (px, y0 + 12)], fill=INK, width=2)
        d.line([(px, y1 - 12), (px, y1 - 4)], fill=INK, width=2)
    d.rectangle([x0 + 24, y0 + 18, x0 + 68, y0 + 56], fill=(22, 120, 60),
                outline=INK, width=2)
    d.text((x0 + 38, y0 + 28), "AI", font=font(SANS_B, 20),
           fill=(255, 255, 255))
    d.text((x0 + 26, y0 + 62), "NVIDIA", font=font(SANS_B, 10), fill=INK)


def draw_cheetah(d, x0, y0, x1, y1):
    """Cheetah face, inside 92x80: tawny fur, black spots, ears."""
    d.rectangle([x0, y0, x1, y1], fill=(238, 226, 190), outline=INK, width=2)
    d.ellipse([x0 + 16, y0 + 6, x0 + 30, y0 + 20], fill=(210, 150, 70),
              outline=INK, width=2)
    d.ellipse([x0 + 62, y0 + 6, x0 + 76, y0 + 20], fill=(210, 150, 70),
              outline=INK, width=2)
    d.ellipse([x0 + 12, y0 + 14, x0 + 80, y0 + 74], fill=(220, 165, 85),
              outline=INK, width=2)
    for sx, sy in ((x0 + 26, y0 + 34), (x0 + 46, y0 + 28), (x0 + 64, y0 + 36),
                   (x0 + 36, y0 + 52), (x0 + 58, y0 + 54), (x0 + 70, y0 + 60),
                   (x0 + 28, y0 + 62), (x0 + 48, y0 + 66)):
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(30, 30, 30))
    d.ellipse([x0 + 30, y0 + 38, x0 + 42, y0 + 48], fill=(255, 255, 255),
              outline=INK)
    d.ellipse([x0 + 50, y0 + 38, x0 + 62, y0 + 48], fill=(255, 255, 255),
              outline=INK)
    d.ellipse([x0 + 34, y0 + 41, x0 + 39, y0 + 46], fill=(20, 20, 20))
    d.ellipse([x0 + 54, y0 + 41, x0 + 59, y0 + 46], fill=(20, 20, 20))
    d.polygon([(x0 + 42, y0 + 56), (x0 + 50, y0 + 56), (x0 + 46, y0 + 64)],
              fill=(200, 120, 130), outline=INK)


def draw_bottle(d, x0, y0, x1, y1):
    """Illicit liquor bottle under a red cross, inside 92x80."""
    d.rectangle([x0, y0, x1, y1], fill=(240, 232, 220), outline=INK, width=2)
    d.polygon([(x0 + 34, y0 + 8), (x0 + 50, y0 + 8), (x0 + 50, y0 + 24),
               (x0 + 60, y0 + 34), (x0 + 60, y0 + 68), (x0 + 24, y0 + 68),
               (x0 + 24, y0 + 34), (x0 + 34, y0 + 24)], fill=(90, 60, 40),
              outline=INK, width=2)
    d.rectangle([x0 + 28, y0 + 40, x0 + 56, y0 + 58], fill=(240, 230, 200),
                outline=INK)
    d.text((x0 + 33, y0 + 44), "XXX", font=font(SANS_B, 11), fill=RED)
    d.line([(x0 + 66, y0 + 10), (x0 + 88, y0 + 32)], fill=RED, width=5)
    d.line([(x0 + 88, y0 + 10), (x0 + 66, y0 + 32)], fill=RED, width=5)
    d.text((x0 + 6, y0 + 70), "32 DEAD", font=font(SANS_B, 9), fill=RED)


def draw_podium(d, x0, y0, x1, y1):
    """Podium with the Indian tricolour, inside 92x80."""
    d.rectangle([x0, y0, x1, y1], fill=(232, 236, 240), outline=INK, width=2)
    d.line([(x0 + 10, y0 + 8), (x0 + 10, y0 + 56)], fill=INK, width=2)
    d.rectangle([x0 + 10, y0 + 8, x0 + 44, y0 + 16], fill=(255, 153, 51))
    d.rectangle([x0 + 10, y0 + 16, x0 + 44, y0 + 24], fill=(255, 255, 255),
                outline=INK)
    d.rectangle([x0 + 10, y0 + 24, x0 + 44, y0 + 32], fill=(19, 136, 8))
    d.ellipse([x0 + 22, y0 + 17, x0 + 30, y0 + 23], outline=NAVY, width=1)
    d.rectangle([x0 + 44, y0 + 52, x0 + 88, y0 + 76], fill=(96, 84, 66),
                outline=INK, width=2)
    d.text((x0 + 47, y0 + 60), "CONGRESS", font=font(SANS_B, 8),
           fill=(255, 255, 255))


def draw_summit(d, x0, y0, x1, y1):
    """G20 table: globe, small flag, empty chair, inside 92x80."""
    d.rectangle([x0, y0, x1, y1], fill=(226, 232, 238), outline=INK, width=2)
    d.ellipse([x0 + 26, y0 + 10, x0 + 66, y0 + 50], fill=(120, 170, 210),
              outline=INK, width=2)
    d.ellipse([x0 + 34, y0 + 18, x0 + 50, y0 + 34], fill=(90, 160, 90))
    d.ellipse([x0 + 48, y0 + 36, x0 + 60, y0 + 46], fill=(90, 160, 90))
    d.line([(x0 + 6, y0 + 10), (x0 + 6, y0 + 44)], fill=INK, width=2)
    d.rectangle([x0 + 6, y0 + 10, x0 + 24, y0 + 20], fill=(178, 34, 34),
                outline=INK)
    d.rectangle([x0 + 6, y0 + 20, x0 + 24, y0 + 24], fill=(255, 255, 255),
                outline=INK)
    d.rectangle([x0 + 6, y0 + 24, x0 + 24, y0 + 32], fill=(0, 57, 166),
                outline=INK)
    d.rectangle([x0 + 70, y0 + 56, x0 + 88, y0 + 62], fill=(200, 200, 200),
                outline=INK)
    d.line([(x0 + 73, y0 + 56), (x0 + 73, y0 + 38)], fill=INK, width=2)
    d.line([(x0 + 85, y0 + 56), (x0 + 85, y0 + 38)], fill=INK, width=2)
    d.text((x0 + 6, y0 + 66), "EMPTY CHAIR", font=font(SANS_B, 9), fill=INK)


# --- schematic world map -------------------------------------------------
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 73),
     (-75, 72), (-60, 62), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
     (-85, 30), (-97, 26), (-105, 20), (-95, 16), (-83, 9), (-90, 14),
     (-105, 22), (-120, 34), (-125, 48), (-140, 60), (-155, 58),
     (-165, 60), (-168, 66)],
    [(-80, 8), (-72, 11), (-60, 8), (-52, 5), (-44, -3), (-35, -8),
     (-40, -20), (-48, -28), (-58, -35), (-65, -42), (-70, -52),
     (-73, -44), (-73, -30), (-77, -12), (-80, 0), (-80, 8)],
    [(-6, 35), (10, 37), (20, 32), (32, 31), (43, 12), (51, 11), (48, 2),
     (40, -10), (36, -18), (32, -26), (26, -34), (18, -34), (12, -18),
     (9, -1), (-8, 4), (-17, 15), (-17, 27), (-6, 35)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 58), (10, 59), (18, 56),
     (21, 55), (28, 59), (30, 70), (45, 68), (60, 69), (75, 72), (100, 76),
     (120, 73), (140, 72), (160, 69), (178, 66), (170, 60), (158, 52),
     (142, 46), (135, 43), (127, 40), (122, 38), (120, 32), (110, 20),
     (105, 9), (100, 7), (97, 16), (92, 21), (88, 22), (80, 13), (77, 8),
     (72, 20), (66, 25), (60, 25), (52, 26), (48, 30), (43, 29), (39, 21),
     (35, 28), (30, 36), (26, 38), (22, 37), (19, 42), (12, 44), (3, 43),
     (-2, 37), (-10, 36)],
    [(113, -22), (114, -32), (124, -33), (130, -32), (137, -35), (140, -38),
     (147, -39), (150, -37), (153, -27), (146, -19), (142, -11), (136, -12),
     (132, -11), (126, -14), (122, -17), (113, -22)],
]

PINS = [  # (label, lon, lat)
    ("1", -100, 39), ("2", 57, 26), ("3", 65, 29), ("4", 47, 25),
    ("5", -98, 31), ("6", -77, 39), ("7", 78, 22), ("8", 77, 28),
    ("9", 85, 20), ("10", 76, 31), ("11", 75, 34), ("12", -79, 45),
]


def draw_map(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(214, 230, 238), outline=INK, width=2)
    mw, mh = x1 - x0, y1 - y0

    def proj(lon, lat):
        return (x0 + (lon + 180) / 360 * mw, y0 + (85 - lat) / 170 * mh)

    for cont in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in cont], fill=(178, 192, 178),
                  outline=(90, 104, 92))
    placed = []
    for num, lon, lat in PINS:
        px, py = proj(lon, lat)
        ox, oy = px, py
        while any((px - qx) ** 2 + (py - qy) ** 2 < 20 ** 2
                  for qx, qy in placed):
            px += 22
            if px > x1 - 12:
                px = ox - 22
        placed.append((px, py))
        if (px, py) != (ox, oy):
            d.line([(ox, oy), (px, py)], fill=RED, width=1)
            d.ellipse([ox - 2, oy - 2, ox + 2, oy + 2], fill=RED)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED,
                  outline=(255, 255, 255), width=2)
        f = font(SANS_B, 11)
        tw = d.textlength(num, font=f)
        d.text((px - tw / 2, py - 8), num, font=f, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    f_small = font(SANS_B, 15)
    top = "THE SATURDAY WORLD  \u2014  ONE DAY \u00b7 THE WHOLE WORLD"
    tw = d.textlength(top, font=f_small)
    d.text(((W - tw) / 2, 12), top, font=f_small, fill=INK)
    f_date = font(SERIF_B, 52)
    date = "SATURDAY, 5 DECEMBER 2026"
    tw = d.textlength(date, font=f_date)
    d.text(((W - tw) / 2, 34), date, font=f_date, fill=INK)
    d.line([(24, 92), (1000, 92)], fill=INK, width=3)
    d.line([(24, 96), (1000, 96)], fill=INK, width=1)
    f_strip = font(SANS, 12)
    strip = "29 STORIES  \u00b7  EVERY ONE SOURCED  \u00b7  WORLD SOIL DAY & INTERNATIONAL VOLUNTEER DAY"
    tw = d.textlength(strip, font=f_strip)
    d.text(((W - tw) / 2, 102), strip, font=f_strip, fill=INK)

    # ---- SATURDAY IN NUMBERS ----
    f_nl = font(SANS_B, 12)
    d.text((24, 122), "SATURDAY IN NUMBERS", font=f_nl, fill=INK)
    d.text((1000 - d.textlength("ALL FIGURES FROM TODAY'S REPORTING", font=f_nl),
            122), "ALL FIGURES FROM TODAY'S REPORTING", font=f_nl, fill=SLATE)
    numbers = [
        ("$48,688", "BITCOIN'S FRIDAY LOW"),
        ("-18.5%", "BITCOIN'S WEEKLY FALL"),
        ("6", "MONTHS FOR BOLTON"),
        ("65", "YRS SINCE LAST EXECUTION"),
        ("66", "CHEETAHS AT KUNO NOW"),
        ("32", "ODISHA HOOCH DEATHS"),
    ]
    bw, bgap = 156, 8
    for i, (num, cap) in enumerate(numbers):
        bx = 24 + i * (bw + bgap)
        d.rectangle([bx, 140, bx + bw, 184], fill=PANEL, outline=INK, width=1)
        f_num = font(SERIF_B, 24)
        d.text((bx + 8, 144), num, font=f_num, fill=RED)
        f_cap = font(SANS_B, 9)
        d.text((bx + 8, 172), cap, font=f_cap, fill=INK)

    # ---- lead: bitcoin ----
    lx, ly, lw, lh = 24, 192, 976, 118
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=PANEL, outline=INK, width=2)
    draw_chart(d, lx + 12, ly + 12, lx + 270, ly + lh - 28)
    tx = lx + 284
    tag(d, tx, ly + 10, "CONFIRMED")
    d.text((tx + 108, ly + 11), "MARKETS  \u00b7  NEW YORK", font=font(SANS_B, 11),
           fill=SLATE)
    f_src = font(SANS_B, 11)
    src = "Source: WALL STREET JOURNAL"
    d.text((lx + lw - 8 - d.textlength(src, font=f_src), ly + 11), src,
           font=f_src, fill=SLATE)
    f_h = font(SERIF_B, 28)
    d.text((tx, ly + 32), "BITCOIN CRASHES BELOW $50,000", font=f_h, fill=INK)
    f_b = font(SANS, 13)
    d.text((tx, ly + 66),
           "Worst week since Nov 2022 as AI encryption fears grip crypto;",
           font=f_b, fill=INK)
    d.text((tx, ly + 83),
           "gold climbs past $3,790 and Coinbase calls a \u201cCode Red\u201d.",
           font=f_b, fill=INK)
    f_w = font(SANS_B, 11)
    d.text((lx + 12, ly + lh - 18),
           "WHY IT MATTERS: Fear that AI can break encryption now moves gold, stocks and banks.",
           font=f_w, fill=TEAL)

    # ---- twelve illustrated cards, 3 x 4 ----
    cards = [
        ("F-16 DOWN NEAR HORMUZ",
         "Pilot rescued by drone boat after the jet goes down; cause unclear.",
         "A downed jet raises the Iran war's stakes.", "WSJ / CNN",
         "CONFIRMED", draw_jet, "CAUSE: UNVERIFIED CLAIM"),
        ("MILITANTS SEIZE BARRICK CAMP",
         "Gunmen storm the Reko Diq camp and seize hostages, including foreigners.",
         "A flagship foreign mine becomes a target.", "REUTERS",
         "CONFIRMED", draw_mine, None),
        ("HOUTHI MISSILE AT RIYADH",
         "Coalition says it destroyed a ballistic missile aimed at the Riyadh region.",
         "Missiles now reach the Saudi capital region.", "REUTERS",
         "OFFICIAL", draw_missile, None),
        ("BOLTON GETS 6 MONTHS",
         "Ex-Trump adviser jailed over classified material; $2.25m fine, pension lost.",
         "A top adviser jailed over his own memoir.", "WALL STREET JOURNAL",
         "OFFICIAL", draw_court, None),
        ("FORT HOOD EXECUTION CLEARED",
         "Court clears the Army's first execution in 65 years \u2014 by firing squad, 1 p.m.",
         "The first military execution since 1961.", "REUTERS",
         "TODAY", draw_gate, None),
        ("TRUMP PARDONS BILLIE HOLIDAY",
         "Posthumous pardon for the jazz singer's 1947 drug conviction, 67 years on.",
         "A 1947 case, closed 67 years after her death.", "REUTERS / AP",
         "OFFICIAL", draw_mic, None),
        ("CHESS: GAME 9 IS A DRAW",
         "Gukesh and Sindarov draw Game 9 in 41 moves; Sindarov leads 5\u00bd\u20133\u00bd.",
         "Sindarov stays two points clear of Gukesh.", "THE HINDU",
         "CONFIRMED", draw_chess, None),
        ("PUTIN 'WON'T COME TO G20'",
         "Trump says Putin is unlikely at the G20; Lavrov will lead Russia's team.",
         "No Putin at the table dims Ukraine hopes.", "REUTERS",
         "OFFICIAL", draw_summit, None),
        ("FOUR CUBS AT KUNO",
         "A Botswana-born cheetah births four cubs at Kuno; India's count rises to 66.",
         "India's cheetah project hits a milestone.", "INDIAN MEDIA",
         "OFFICIAL", draw_cheetah, None),
        ("TRUMP BACKS HUANG",
         "Trump defends Huang a day after the Nvidia chief's bruising Senate hearing.",
         "The White House stands by its chip chief.", "BBC",
         "OFFICIAL", draw_chip, None),
        ("HOOCH TOLL RISES TO 32",
         "Death toll in Odisha's hooch tragedy rises to 32; Crime Branch probe ordered.",
         "India's deadliest hooch case in years.", "INDIAN MEDIA",
         "REPORTED", draw_bottle, None),
        ("AMARINDER BACK IN CONGRESS",
         "Amarinder Singh returns to Congress, vowing a 'bloody good fight' in Punjab.",
         "A big-name homecoming before Punjab polls.", "TOI",
         "CONFIRMED", draw_podium, None),
    ]
    cw, ch, gap = 320, 108, 8
    for i, (head, body, why, src, status, art, banner) in enumerate(cards):
        cx = 24 + (i % 3) * (cw + gap)
        cy = 318 + (i // 3) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=PANEL, outline=INK, width=2)
        art(d, cx + 8, cy + 8, cx + 100, cy + 88)
        tx = cx + 108
        tag(d, tx, cy + 6, status, fill=CHIP_FILL[status], size=10)
        f_src = font(SANS_B, 9)
        sw = d.textlength(src, font=f_src)
        d.text((cx + cw - sw - 8, cy + 8), src, font=f_src, fill=SLATE)
        f_ch = font(SERIF_B, 15)
        head_y = cy + 24
        if banner:
            tag(d, tx, cy + 22, banner, fill=ORANGE, size=9)
            head_y = cy + 38
            head_lines = wrap(d, head, f_ch, cw - 116)
            if len(head_lines) > 1:
                f_ch = font(SERIF_B, 13)
                head_lines = wrap(d, head, f_ch, cw - 116)[:1]
            else:
                head_lines = head_lines[:1]
        else:
            head_lines = wrap(d, head, f_ch, cw - 116)[:2]
        for j, line in enumerate(head_lines):
            d.text((tx, head_y + j * 17), line, font=f_ch, fill=INK)
        f_cb = font(SANS, 10)
        for j, line in enumerate(wrap(d, body, f_cb, cw - 116)[:2]):
            d.text((tx, cy + 60 + j * 12), line, font=f_cb, fill=INK)
        f_w = font(SANS_B, 9)
        d.text((cx + 8, cy + ch - 15), "WHY IT MATTERS: " + why, font=f_w,
               fill=TEAL)

    # ---- world map ----
    mx, my, mw, mh = 24, 782, 976, 78
    draw_map(d, mx, my, mx + mw, my + mh)
    f_m = font(SANS_B, 12)
    d.text((mx + 8, my + 4), "WHERE IT HAPPENED \u2014 SCHEMATIC MAP",
           font=f_m, fill=INK)
    d.text((mx + 8, my + mh - 18),
           "1 New York \u00b7 2 Hormuz \u00b7 3 Reko Diq \u00b7 4 Riyadh \u00b7 "
           "5 Fort Hood \u00b7 6 Washington",
           font=font(SANS, 11), fill=INK)
    d.text((mx + 560, my + mh - 18),
           "7 Kuno \u00b7 8 New Delhi \u00b7 9 Odisha \u00b7 10 Punjab \u00b7 "
           "11 Kashmir \u00b7 12 Ottawa",
           font=font(SANS, 11), fill=INK)

    # ---- IN BRIEF digest ----
    dy = 866
    f_dh = font(SERIF_B, 16)
    d.text((24, dy), "IN BRIEF \u2014 THE REST OF THE DAY", font=f_dh, fill=INK)
    d.line([(24, dy + 22), (1000, dy + 22)], fill=INK, width=2)
    digest = [
        ("Huang to face House intelligence panel on Dec 10", "REUTERS"),
        ("Chinese hackers blamed for US agency breaches", "NYT"),
        ("Qatar emir and Trump discuss Gaza, shipping", "REUTERS"),
        ("Latin America bloc presses claim to lead the UN", "REUTERS"),
        ("Mamata Banerjee apologises to Bengal voters", "NDTV"),
        ("Rains and snow end Kashmir dry spell", "INDIAN MEDIA"),
        ("Ex-minister Madan Mitra dies at 72", "INDIAN MEDIA"),
        ("Four tigers found dead in Maharashtra sanctuary", "INDIAN MEDIA"),
        ("Gagan Narang elected IOA president unopposed", "INDIAN MEDIA"),
        ("SMAT final: Baroda v Andhra; Suryakumar 10,000 T20 runs", "CRICBUZZ"),
        ("Suruchi Singh takes shooting World Cup bronze", "ISSF"),
        ("CAT 2026 answer key released", "IIM INDORE"),
        ("India Biennale \u201926 opens in New Delhi", "INDIAN MEDIA"),
        ("CBS links Nvidia partner VSTECS to Chinese state", "CBS"),
        ("Carney welcomes Modi to Canada for bilateral visit", "CANADIAN MEDIA"),
        ("Coinbase calls \u201cCode Red\u201d on post-quantum crypto", "WSJ"),
    ]
    f_di = font(SANS, 11)
    f_ds = font(SANS_B, 10)
    cols = [digest[i::2] for i in range(2)]
    col_w = 484
    for ci, col in enumerate(cols):
        cx = 24 + ci * (col_w + 8)
        for ri, (text, src) in enumerate(col):
            yy = dy + 28 + ri * 12
            d.text((cx, yy), "\u2022 " + text, font=f_di, fill=INK)
            sw = d.textlength(" [" + src + "]", font=f_ds)
            d.text((cx + col_w - sw, yy), "[" + src + "]", font=f_ds,
                   fill=SLATE)

    # ---- footer: date check + legend ----
    fy = 993
    d.line([(24, fy), (1000, fy)], fill=INK, width=2)
    f_f = font(SANS, 10)
    d.text((24, fy + 4),
           "DATE CHECK \u2014 NOT 5 DECEMBER, LEFT OUT: RBI rate hike (4 Dec) \u00b7 "
           "Huang grilling (4 Dec) \u00b7 Kyiv strikes (4 Dec) \u00b7 "
           "Lebanon grenade (3 Dec) \u00b7 Sarov fire (4 Dec) \u00b7 "
           "Tunisia sinking (4 Dec)",
           font=f_f, fill=RED)
    d.text((24, fy + 16),
           "STATUS: CONFIRMED = 2+ outlets \u00b7 OFFICIAL = agency / govt / court "
           "\u00b7 REPORTED = aid tally \u00b7 CLAIM = one side, unverified "
           "\u00b7 TODAY = due 5 Dec  \u00b7  29 STORIES, ALL SOURCED",
           font=font(SANS_B, 10), fill=SLATE)

    img.save("entry.png", format="PNG", optimize=True)
    h = hashlib.sha256(open("entry.png", "rb").read()).hexdigest()
    print("entry.png sha256:", h)


if __name__ == "__main__":
    main()

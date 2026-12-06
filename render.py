#!/usr/bin/env python3
"""news-image-20261205 v4 — draws THE SATURDAY WORLD, a one-page front page
for Saturday 5 December 2026, as a 1024x1024 PNG. Pure Pillow, no network,
no clock, no randomness: the same input always yields the same bytes."""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette: newsprint paper, ink, one red, one navy, one gold ---
PAPER = (247, 243, 234)
INK = (26, 26, 26)
MUTED = (90, 86, 78)
RULE = (180, 172, 158)
RED = (176, 30, 30)
NAVY = (31, 58, 95)
GOLD = (176, 138, 28)
SKY_NIGHT = (16, 22, 44)
CARD_BG = (255, 255, 255)
CHIP_OFFICIAL = (27, 94, 46)
CHIP_CONFIRMED = (31, 58, 95)
CHIP_REPORTED = (122, 90, 10)
CHIP_CLAIM = (120, 40, 40)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS_OB = lambda s: font("DejaVuSansMono-Oblique.ttf", s)  # unused spare

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, fnt, width):
    """Greedy word wrap; returns list of lines that fit `width` px."""
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_lines(x, y, lines, fnt, fill=INK, leading=None, align="left", box_w=None):
    """Draw lines top-down; returns y just below the last line."""
    lh = leading if leading is not None else int(fnt.size * 1.22)
    for ln in lines:
        if align == "center" and box_w is not None:
            d.text((x + (box_w - d.textlength(ln, font=fnt)) / 2, y), ln, font=fnt, fill=fill)
        else:
            d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def chip(x, y, label, color):
    """Status chip: filled rounded rect + white bold label. Returns right edge."""
    fnt = SANS_B(9)
    tw = d.textlength(label, font=fnt)
    w_ = int(tw) + 12
    d.rounded_rectangle([x, y, x + w_, y + 14], radius=3, fill=color)
    d.text((x + 6, y + 2), label, font=fnt, fill=(255, 255, 255))
    return x + w_


def rule_h(x0, x1, y, fill=RULE, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def card_frame(x0, y0, x1, y1, fill=CARD_BG):
    d.rounded_rectangle([x0, y0, x1, y1], radius=4, fill=fill, outline=RULE, width=1)

# ============================================================ MASTHEAD
MX = 24                      # side margin
CW = W - 2 * MX              # content width = 976
rule_h(MX, W - MX, 10, fill=INK, width=3)
d.text((MX, 16), "THE SATURDAY WORLD", font=SERIF_B(56), fill=INK)
d.text((W - MX - d.textlength("EST. 2026 · ONE DAY, ONE PAGE", font=SANS_B(10)),
        30), "EST. 2026 · ONE DAY, ONE PAGE", font=SANS_B(10), fill=MUTED)
rule_h(MX, W - MX, 84, fill=INK, width=2)
d.text((MX, 88), "SATURDAY 5 DECEMBER 2026", font=SANS_B(21), fill=RED)
sub = "30 stories — every item checked against a report dated this day"
d.text((W - MX - d.textlength(sub, font=SANS(11)), 93), sub, font=SANS(11), fill=MUTED)

# ============================================================ NUMBERS STRIP
# Six hard same-day numbers only: no cumulative tolls, no market trivia.
NY0, NY1 = 114, 172
d.rectangle([MX, NY0, W - MX, NY1], fill=NAVY)
d.text((MX + 10, NY0 + 4), "SATURDAY IN NUMBERS", font=SANS_B(10), fill=(255, 214, 120))
NUMBERS = [
    ("12", "killed in Russian\nstrikes on Ukraine"),
    ("25 + 123", "cruise missiles &\ndrones fired at Ukraine"),
    ("7", "candidates on\nGambia's ballot"),
    ("11,130", "tents flooded in Gaza's\nSaturday storm"),
    ("1961", "last U.S. military\nexecution before today"),
    ("33", "dead in Odisha hooch\ntragedy; toll updated Sat"),
]
cell_w = CW / 6
for i, (num, cap) in enumerate(NUMBERS):
    cx = MX + i * cell_w
    if i:
        d.line([(cx, NY0 + 8), (cx, NY1 - 8)], fill=(90, 110, 150), width=1)
    nf = SANS_B(20 if len(num) <= 6 else 16)
    d.text((cx + 10, NY0 + 14), num, font=nf, fill=(255, 255, 255))
    text_lines(cx + 10, NY0 + 36, cap.split("\n"), SANS(9),
               fill=(205, 216, 232), leading=10.5)

# ============================================================ BIG 3 SCENES
def scene_ukraine(x0, y0, w_, h_):
    """Blackout city skyline at night + power pylon + strike glow."""
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=SKY_NIGHT)
    # strike glow low on the horizon, upper right: irregular hot core
    d.ellipse([x0 + w_ - 96, y0 + 26, x0 + w_ - 40, y0 + 66], fill=(200, 100, 25))
    d.ellipse([x0 + w_ - 84, y0 + 34, x0 + w_ - 52, y0 + 60], fill=(235, 150, 40))
    d.ellipse([x0 + w_ - 76, y0 + 40, x0 + w_ - 60, y0 + 54], fill=(255, 205, 90))
    # stars
    for sx, sy in [(18, 12), (52, 26), (96, 10), (140, 22), (180, 12), (230, 26), (268, 14)]:
        d.ellipse([x0 + sx, y0 + sy, x0 + sx + 2, y0 + sy + 2], fill=(220, 220, 200))
    # blacked-out skyline silhouettes, back row
    base = y0 + h_
    for bx, bw, bh in [(0, 34, 52), (34, 26, 70), (60, 40, 46), (100, 30, 64),
                       (130, 36, 50), (166, 28, 74), (194, 42, 56), (236, 30, 66),
                       (266, 34, 48), (300, 22, 60)]:
        d.rectangle([x0 + bx, base - bh, x0 + bx + bw, base], fill=(8, 10, 24))
    # one lit window strip low on two blocks (emergency light)
    d.rectangle([x0 + 66, base - 30, x0 + 94, base - 26], fill=(255, 190, 60))
    # power pylon, foreground left (light enough to read against the night)
    px = x0 + 26
    d.polygon([(px, base - 96), (px + 16, base - 96), (px + 12, base - 40),
               (px + 4, base - 40)], fill=(78, 84, 112))
    d.line([(px - 12, base - 88), (px + 28, base - 88)], fill=(78, 84, 112), width=3)
    d.line([(px - 8, base - 70), (px + 24, base - 70)], fill=(78, 84, 112), width=3)
    d.ellipse([px + 5, base - 100, px + 11, base - 94], fill=(255, 80, 60))
    d.line([(px - 12, base - 88), (x0, base - 84)], fill=(60, 64, 84), width=1)
    d.line([(px + 28, base - 88), (x0 + w_, base - 92)], fill=(60, 64, 84), width=1)
    # searchlight beams from the ground
    d.polygon([(x0 + 210, base), (x0 + 236, base), (x0 + 300, y0 + 6),
               (x0 + 316, y0 + 6)], fill=(70, 80, 120))
    d.polygon([(x0 + 120, base), (x0 + 138, base), (x0 + 96, y0 + 20),
               (x0 + 108, y0 + 20)], fill=(60, 70, 105))


def scene_forthood(x0, y0, w_, h_):
    """Dawn sky, U.S. flag at half-mast, low stone wall, Fort Hood gate."""
    # dawn gradient bands
    bands = [(250, 190, 120), (240, 160, 100), (225, 130, 95), (200, 110, 95),
             (170, 95, 95), (140, 85, 95)]
    bh = h_ / len(bands)
    for i, c in enumerate(bands):
        d.rectangle([x0, y0 + i * bh, x0 + w_, y0 + (i + 1) * bh], fill=c)
    # sun low on the horizon, top right — clear of the gate sign
    d.ellipse([x0 + w_ - 64, y0 + 8, x0 + w_ - 28, y0 + 44],
              fill=(255, 225, 150))
    # flag pole + flag at half-mast
    fx = x0 + 52
    d.rectangle([fx, y0 + 10, fx + 4, y0 + h_ - 26], fill=(60, 60, 60))
    d.ellipse([fx - 1, y0 + 6, fx + 5, y0 + 12], fill=(200, 180, 60))
    # flag: 13 stripes simplified + blue canton, hanging at half mast
    fw, fh = 74, 40
    fy = y0 + 18
    for s in range(7):
        col = (178, 34, 52) if s % 2 == 0 else (245, 245, 245)
        d.rectangle([fx + 4, fy + s * (fh // 7), fx + 4 + fw, fy + (s + 1) * (fh // 7)],
                    fill=col)
    d.rectangle([fx + 4, fy, fx + 4 + 30, fy + 18], fill=(31, 58, 95))
    for sx in (8, 16, 24):
        for sy in (5, 11):
            d.ellipse([fx + 4 + sx, fy + sy, fx + 8 + sx, fy + sy + 3],
                      fill=(255, 255, 255))
    # low stone wall + gate sign
    d.rectangle([x0, y0 + h_ - 26, x0 + w_, y0 + h_], fill=(96, 90, 82))
    d.rectangle([x0 + 150, y0 + h_ - 52, x0 + w_ - 14, y0 + h_ - 26], fill=(70, 66, 60))
    d.text((x0 + 158, y0 + h_ - 50), "FORT HOOD", font=SANS_B(15), fill=(240, 235, 220))
    d.text((x0 + 158, y0 + h_ - 33), "TEXAS  ·  EST. 1942", font=SANS(8), fill=(210, 205, 195))


def scene_rekodiq(x0, y0, w_, h_):
    """Desert mine at dusk: headframe tower, open pit, convoy dust."""
    sky = [(232, 190, 130), (224, 170, 110), (210, 150, 95), (195, 135, 90)]
    bh = h_ * 0.55 / len(sky)
    for i, c in enumerate(sky):
        d.rectangle([x0, y0 + i * bh, x0 + w_, y0 + (i + 1) * bh], fill=c)
    # mountain ridge
    d.polygon([(x0, y0 + 66), (x0 + 60, y0 + 30), (x0 + 120, y0 + 58),
               (x0 + 180, y0 + 26), (x0 + 240, y0 + 56), (x0 + w_, y0 + 40),
               (x0 + w_, y0 + 76), (x0, y0 + 76)], fill=(150, 105, 70))
    # desert floor
    d.rectangle([x0, y0 + 76, x0 + w_, y0 + h_], fill=(196, 148, 92))
    d.polygon([(x0, y0 + 76), (x0 + w_, y0 + 76), (x0 + w_, y0 + h_),
               (x0, y0 + h_)], fill=(188, 138, 84))
    # open pit, terraced
    d.polygon([(x0 + 190, y0 + 78), (x0 + w_ - 8, y0 + 78), (x0 + w_ - 26, y0 + h_ - 6),
               (x0 + 208, y0 + h_ - 6)], fill=(120, 84, 56))
    d.polygon([(x0 + 200, y0 + 92), (x0 + w_ - 12, y0 + 92), (x0 + w_ - 20, y0 + h_ - 16),
               (x0 + 206, y0 + h_ - 16)], fill=(100, 68, 44))
    # headframe tower (light enough to read against the dusk sky)
    hx = x0 + 96
    d.polygon([(hx - 26, y0 + h_ - 8), (hx - 12, y0 + 26), (hx + 12, y0 + 26),
               (hx + 26, y0 + h_ - 8)], fill=(110, 88, 66))
    d.rectangle([hx - 14, y0 + 18, hx + 14, y0 + 30], fill=(110, 88, 66))
    d.line([(hx - 12, y0 + 30), (hx + 60, y0 + 78)], fill=(60, 46, 36), width=2)
    # convoy truck + dust
    d.rectangle([x0 + 22, y0 + h_ - 30, x0 + 62, y0 + h_ - 18], fill=(90, 70, 50))
    d.rectangle([x0 + 48, y0 + h_ - 40, x0 + 62, y0 + h_ - 30], fill=(110, 86, 62))
    d.ellipse([x0 + 28, y0 + h_ - 18, x0 + 36, y0 + h_ - 10], fill=(40, 32, 26))
    d.ellipse([x0 + 48, y0 + h_ - 18, x0 + 56, y0 + h_ - 10], fill=(40, 32, 26))
    for dx, dy, r in [(70, -22, 7), (80, -28, 9), (92, -22, 6)]:
        d.ellipse([x0 + dx - r, y0 + h_ + dy - r, x0 + dx + r, y0 + h_ + dy + r],
                  fill=(214, 178, 130))


# ============================================================ BIG 3 CARDS
BIG3 = [
    dict(num=1, kicker="UKRAINE  ·  WAR", scene=scene_ukraine,
         head="RUSSIAN STRIKES KILL 12 IN UKRAINE",
         detail="25 missiles and 123 drones overnight; Kaniv dam hit, Pryluky left without power.",
         why="WHY IT MATTERS: the grid war grinds on — winter blackouts are now the weapon.",
         chip="CONFIRMED", color=CHIP_CONFIRMED, src="Reuters"),
    dict(num=2, kicker="UNITED STATES  ·  JUSTICE", scene=scene_forthood,
         head="FORT HOOD FIRING-SQUAD EXECUTION",
         detail="Nidal Hasan pronounced dead 1:17 p.m. CT — first U.S. military execution since 1961.",
         why="WHY IT MATTERS: first firing squad since WWII ends a 17-year wait for the 2009 victims.",
         chip="OFFICIAL", color=CHIP_OFFICIAL, src="AP / U.S. Army"),
    dict(num=3, kicker="PAKISTAN  ·  SIEGE", scene=scene_rekodiq,
         head="REKO DIQ SIEGE ENDS, 8 HOSTAGES DEAD",
         detail="Operation ends Saturday night; 7 attackers dead, 1 soldier dead, 1,000+ evacuated.",
         why="WHY IT MATTERS: deadliest attack yet on Pakistan's flagship copper-gold mine.",
         chip="OFFICIAL", color=CHIP_OFFICIAL, src="AP"),
]
BY0, BY1 = 176, 436
bw = (CW - 2 * 10) / 3
for i, c in enumerate(BIG3):
    x0 = MX + i * (bw + 10)
    x1 = x0 + bw
    card_frame(x0, BY0, x1, BY1)
    # number badge, centred digit
    d.ellipse([x0 + 8, BY0 + 8, x0 + 26, BY0 + 26], fill=RED)
    d.text(((x0 + 8 + x0 + 26) / 2, (BY0 + 8 + BY0 + 26) / 2), str(c["num"]),
           font=SANS_B(12), fill=(255, 255, 255), anchor="mm")
    d.text((x0 + 32, BY0 + 10), c["kicker"], font=SANS_B(10), fill=RED)
    c["scene"](x0 + 8, BY0 + 30, bw - 16, 112)
    y = BY0 + 148
    y = text_lines(x0 + 10, y, wrap(c["head"], SANS_B(15), bw - 20), SANS_B(15),
                   leading=18)
    y += 2
    y = text_lines(x0 + 10, y, wrap(c["detail"], SANS(10), bw - 20), SANS(10),
                   leading=12)
    y += 3
    y = text_lines(x0 + 10, y, wrap(c["why"], SANS(9), bw - 20), SANS(9),
                   fill=MUTED, leading=11)
    cy = BY1 - 20
    chip(x0 + 10, cy, c["chip"], c["color"])
    src = "Source: " + c["src"]
    d.text((x1 - 10 - d.textlength(src, font=SANS(9)), cy + 2), src,
           font=SANS(9), fill=MUTED)

# ============================================================ SMALL CARD SCENES
def sc_gambia(x0, y0, w_, h_):
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(232, 220, 190))
    d.rectangle([x0, y0 + h_ - 12, x0 + w_, y0 + h_], fill=(150, 110, 60))
    # ballot drum + falling marbles
    d.rectangle([x0 + w_ // 2 - 16, y0 + 14, x0 + w_ // 2 + 16, y0 + h_ - 12],
                fill=(120, 80, 40))
    d.ellipse([x0 + w_ // 2 - 20, y0 + 10, x0 + w_ // 2 + 20, y0 + 18],
              fill=(90, 60, 28))
    for mx, my, col in [(w_ // 2 - 26, 4, (176, 30, 30)), (w_ // 2 + 8, 0, (31, 58, 95)),
                        (w_ // 2 + 30, 8, (176, 138, 28))]:
        d.ellipse([x0 + mx - 4, y0 + my, x0 + mx + 4, y0 + my + 8], fill=col)


def sc_doha(x0, y0, w_, h_):
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(200, 215, 230))
    d.rectangle([x0, y0 + h_ - 10, x0 + w_, y0 + h_], fill=(120, 130, 140))
    for bx, bw, bh in [(8, 14, 26), (28, 12, 34), (46, 16, 22), (68, 12, 30),
                       (86, 14, 24), (108, 16, 36), (130, 12, 20), (148, 14, 28)]:
        d.rectangle([x0 + bx, y0 + h_ - 10 - bh, x0 + bx + bw, y0 + h_ - 10],
                    fill=(70, 90, 115))
    # dome
    d.pieslice([x0 + w_ // 2 - 12, y0 + 2, x0 + w_ // 2 + 12, y0 + 22],
               180, 360, fill=(176, 138, 28))


def sc_gaza(x0, y0, w_, h_):
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(150, 165, 180))
    d.rectangle([x0, y0 + h_ - 12, x0 + w_, y0 + h_], fill=(90, 110, 130))
    for tx in (12, 62, 112, 152):
        d.polygon([(x0 + tx, y0 + 18), (x0 + tx + 14, y0 + 4),
                   (x0 + tx + 28, y0 + 18)], fill=(240, 235, 220))
        d.rectangle([x0 + tx, y0 + 18, x0 + tx + 28, y0 + h_ - 12],
                    fill=(210, 200, 180))
    for rx, ry in [(30, 2), (80, 8), (130, 2), (160, 10), (55, 14)]:
        d.line([(x0 + rx, y0 + ry), (x0 + rx - 3, y0 + ry + 7)], fill=(230, 240, 250),
               width=2)


def sc_riyadh(x0, y0, w_, h_):
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(24, 30, 52))
    # interceptor arc + burst, drawn large enough to read at 36px tall
    d.arc([x0 + 6, y0 - 26, x0 + w_ - 6, y0 + h_ + 8], 205, 335,
          fill=(255, 200, 80), width=4)
    cx, cy = x0 + w_ - 36, y0 + 12
    for dx, dy in [(0, -11), (9, -6), (11, 5), (0, 11), (-11, 5), (-9, -6)]:
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=(255, 220, 120), width=3)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 240, 180))
    # city lights
    for bx in (10, 40, 70, 100, 130, 160):
        d.rectangle([x0 + bx, y0 + h_ - 14, x0 + bx + 12, y0 + h_], fill=(60, 70, 100))


def sc_f1(x0, y0, w_, h_):
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(40, 40, 48))
    # track + car
    d.rectangle([x0, y0 + h_ - 16, x0 + w_, y0 + h_], fill=(90, 90, 96))
    d.line([(x0, y0 + h_ - 16), (x0 + w_, y0 + h_ - 16)], fill=(255, 255, 255), width=2)
    d.polygon([(x0 + 58, y0 + 22), (x0 + 118, y0 + 22), (x0 + 128, y0 + 30),
               (x0 + 52, y0 + 30)], fill=(176, 30, 30))
    d.rectangle([x0 + 78, y0 + 14, x0 + 98, y0 + 22], fill=(120, 20, 20))
    d.ellipse([x0 + 66, y0 + 28, x0 + 78, y0 + 40], fill=(20, 20, 20))
    d.ellipse([x0 + 108, y0 + 28, x0 + 120, y0 + 40], fill=(20, 20, 20))
    # chequered flag
    for r in range(3):
        for c_ in range(3):
            col = (255, 255, 255) if (r + c_) % 2 == 0 else (20, 20, 20)
            d.rectangle([x0 + 140 + c_ * 7, y0 + 4 + r * 7,
                         x0 + 147 + c_ * 7, y0 + 11 + r * 7], fill=col)
    d.line([(x0 + 140, y0 + 4), (x0 + 140, y0 + 30)], fill=(200, 200, 200), width=2)


def sc_chelsea(x0, y0, w_, h_):
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(20, 90, 160))
    # goal + ball + scoreboard
    d.rectangle([x0 + 14, y0 + 10, x0 + 108, y0 + h_ - 8], outline=(255, 255, 255),
                width=3)
    for gx in range(24, 104, 12):
        d.line([(x0 + gx, y0 + 12), (x0 + gx, y0 + h_ - 10)], fill=(200, 220, 240),
               width=1)
    # goal + scoreboard: ball removed — it collided with the "3–0" text
    d.text((x0 + 118, y0 + h_ - 16), "3–0", font=SANS_B(14), fill=(255, 255, 255))


def sc_greece(x0, y0, w_, h_):
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(210, 215, 225))
    # laptop with warning triangle
    d.rectangle([x0 + 44, y0 + 6, x0 + 132, y0 + 30], fill=(40, 50, 70))
    d.rectangle([x0 + 36, y0 + 30, x0 + 140, y0 + 34], fill=(90, 100, 115))
    d.polygon([(x0 + 88, y0 + 10), (x0 + 100, y0 + 26), (x0 + 76, y0 + 26)],
              fill=(255, 200, 40))
    d.text((x0 + 86, y0 + 16), "!", font=SANS_B(10), fill=(20, 20, 20))
    # greek columns
    for cx in (8, 22, 150, 164):
        d.rectangle([x0 + cx, y0 + 12, x0 + cx + 6, y0 + 34], fill=(240, 240, 235))


def sc_znpp(x0, y0, w_, h_):
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(190, 200, 210))
    # cooling towers
    for tx in (30, 78, 126):
        d.polygon([(x0 + tx, y0 + 8), (x0 + tx + 22, y0 + 8),
                   (x0 + tx + 18, y0 + h_ - 6), (x0 + tx + 4, y0 + h_ - 6)],
                  fill=(230, 230, 225))
        d.ellipse([x0 + tx - 2, y0 + 4, x0 + tx + 24, y0 + 12], fill=(200, 200, 195))
    # power line
    d.line([(x0, y0 + 6), (x0 + w_, y0 + 2)], fill=(60, 60, 60), width=2)
    d.line([(x0 + 20, y0 + 6), (x0 + 20, y0 + 16)], fill=(60, 60, 60), width=2)


def sc_bolivia(x0, y0, w_, h_):
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(225, 205, 160))
    # road + truck + blockade
    d.rectangle([x0, y0 + h_ - 14, x0 + w_, y0 + h_], fill=(80, 75, 70))
    d.line([(x0, y0 + h_ - 7), (x0 + w_, y0 + h_ - 7)], fill=(240, 220, 60), width=2)
    d.rectangle([x0 + 14, y0 + 16, x0 + 54, y0 + 28], fill=(150, 60, 40))
    d.rectangle([x0 + 54, y0 + 20, x0 + 66, y0 + 28], fill=(120, 50, 35))
    d.ellipse([x0 + 20, y0 + 28, x0 + 28, y0 + 36], fill=(30, 30, 30))
    d.ellipse([x0 + 54, y0 + 28, x0 + 62, y0 + 36], fill=(30, 30, 30))
    # striped barrier
    for i, col in enumerate([(255, 255, 255), (176, 30, 30)] * 3):
        d.rectangle([x0 + 96 + i * 10, y0 + 12, x0 + 106 + i * 10, y0 + 20], fill=col)
    d.line([(x0 + 96, y0 + 20), (x0 + 96, y0 + h_ - 14)], fill=(60, 60, 60), width=3)
    d.line([(x0 + 156, y0 + 20), (x0 + 156, y0 + h_ - 14)], fill=(60, 60, 60), width=3)


def sc_machado(x0, y0, w_, h_):
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(215, 205, 185))
    d.rectangle([x0, y0 + h_ - 12, x0 + w_, y0 + h_], fill=(100, 95, 88))
    # convoy: two cars
    for cx in (18, 82):
        d.rectangle([x0 + cx, y0 + 20, x0 + cx + 52, y0 + 32], fill=(31, 58, 95))
        d.rectangle([x0 + cx + 12, y0 + 12, x0 + cx + 38, y0 + 20], fill=(31, 58, 95))
        d.ellipse([x0 + cx + 8, y0 + 30, x0 + cx + 16, y0 + 38], fill=(20, 20, 20))
        d.ellipse([x0 + cx + 36, y0 + 30, x0 + cx + 44, y0 + 38], fill=(20, 20, 20))
    # thrown stones
    for sx, sy in [(150, 6), (162, 12), (146, 16)]:
        d.ellipse([x0 + sx, y0 + sy, x0 + sx + 5, y0 + sy + 5], fill=(60, 55, 50))


SMALL = [
    dict(num=4, scene=sc_gambia, head="GAMBIA VOTES",
         detail="Marbles into drums; 7 candidates; Barrow seeks a third term.",
         chip="CONFIRMED", color=CHIP_CONFIRMED, src="Reuters / AP"),
    dict(num=5, scene=sc_doha, head="DOHA FORUM OPENS",
         detail="24th forum: “Redefining Global Trust”; Guterres takes the 2026 award.",
         chip="OFFICIAL", color=CHIP_OFFICIAL, src="QNA"),
    dict(num=6, scene=sc_gaza, head="GAZA STORMS FLOOD TENT CAMPS",
         detail="Third storm wave: 11,130 more tents flooded on Saturday.",
         chip="REPORTED", color=CHIP_REPORTED, src="Gaza Herald"),
    dict(num=7, scene=sc_riyadh, head="HOUTHI MISSILE DOWNED OVER RIYADH",
         detail="Coalition intercepts a ballistic missile; Farasan pier hit, no injuries.",
         chip="OFFICIAL", color=CHIP_OFFICIAL, src="Reuters"),
    dict(num=8, scene=sc_f1, head="HADJAR MAIDEN F1 POLE",
         detail="Abu Dhabi qualifying: 1:23.956, +0.117 over Antonelli.",
         chip="OFFICIAL", color=CHIP_OFFICIAL, src="Formula1.com"),
    dict(num=9, scene=sc_chelsea, head="CHELSEA BEAT 10-MAN LIVERPOOL 3–0",
         detail="Caicedo 17′, Emegha 82′, Estevao 87′ at Stamford Bridge.",
         chip="CONFIRMED", color=CHIP_CONFIRMED, src="Reuters"),
    dict(num=10, scene=sc_greece, head="GREECE TAX PORTAL DOWN AFTER CYBER-ATTACK",
         detail="myAADE offline ~3 hours Saturday; no sign personal data was exposed.",
         chip="CONFIRMED", color=CHIP_CONFIRMED, src="BBC"),
    dict(num=11, scene=sc_znpp, head="ZAPORIZHZHIA POWER LINE RESTORED",
         detail="9th IAEA ceasefire; plant back on the grid after 10 days on diesel.",
         chip="OFFICIAL", color=CHIP_OFFICIAL, src="IAEA"),
    dict(num=12, scene=sc_bolivia, head="BOLIVIA DIESEL STRIKE, DAY SIX",
         detail="Indefinite transport stoppage; talks stalled, roadblocks in three departments.",
         chip="REPORTED", color=CHIP_REPORTED, src="Reuters"),
    dict(num=13, scene=sc_machado, head="MACHADO CONVOY STONED",
         detail="Stones and bottles in western Venezuela; no injuries reported.",
         chip="CONFIRMED", color=CHIP_CONFIRMED, src="Reuters"),
]
SY0 = 442
sw = (CW - 4 * 8) / 5
sh = 126
for r in range(2):
    for c_ in range(5):
        c = SMALL[r * 5 + c_]
        x0 = MX + c_ * (sw + 8)
        y0 = SY0 + r * (sh + 8)
        x1, y1 = x0 + sw, y0 + sh
        card_frame(x0, y0, x1, y1)
        # number badge, centred digit
        d.ellipse([x0 + 5, y0 + 5, x0 + 19, y0 + 19], fill=NAVY)
        d.text(((x0 + 5 + x0 + 19) / 2, (y0 + 5 + y0 + 19) / 2),
               str(c["num"]), font=SANS_B(9), fill=(255, 255, 255), anchor="mm")
        c["scene"](x0 + 5, y0 + 23, sw - 10, 36)
        y = y0 + 62
        y = text_lines(x0 + 6, y, wrap(c["head"], SANS_B(10), sw - 12), SANS_B(10),
                       leading=11.5)
        y = text_lines(x0 + 6, y + 1, wrap(c["detail"], SANS(8), sw - 12), SANS(8),
                       leading=10)
        cy = y1 - 13
        chip(x0 + 6, cy, c["chip"], c["color"])
        src = c["src"]
        d.text((x1 - 5 - d.textlength(src, font=SANS(8)), cy + 2), src,
               font=SANS(8), fill=MUTED)

# ============================================================ WORLD MAP
# Solid filled landmasses (never dotted). Simplified continent outlines in
# lon/lat, equirectangular with lat clipped to [-56, 80]; y compressed so the
# band fits the page. Pins are fanned with leader lines: the dot sits on the
# true place, the numbered circle is offset clear of the cluster.
MAP_X, MAP_Y, MAP_W, MAP_H = MX, 718, 620, 134
KEY_X = MAP_X + MAP_W + 12
KEY_W = W - MX - KEY_X
d.text((MAP_X, 710), "WHERE IT HAPPENED — 13 PICTURED STORIES",
       font=SANS_B(11), fill=INK)
d.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H], fill=(214, 226, 232),
            outline=RULE, width=1)
LAT_TOP, LAT_BOT = 80.0, -56.0


def proj(lon, lat):
    x = MAP_X + (lon + 180.0) / 360.0 * MAP_W
    y = MAP_Y + (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * MAP_H
    return (x, y)


LAND = {
    "N America": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80),
                  (-85, 80), (-80, 73), (-65, 60), (-55, 52), (-60, 47),
                  (-70, 42), (-75, 35), (-80, 26), (-85, 20), (-90, 15),
                  (-95, 16), (-100, 20), (-105, 23), (-110, 28), (-115, 32),
                  (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    "S America": [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, -5),
                  (-40, -10), (-35, -15), (-40, -25), (-50, -30), (-60, -38),
                  (-65, -45), (-70, -52), (-73, -50), (-75, -40), (-80, -30),
                  (-80, -20), (-80, -10)],
    "Africa": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31),
               (35, 28), (40, 15), (43, 11), (48, 11), (51, 10), (45, 0),
               (40, -10), (35, -20), (32, -28), (25, -34), (18, -35),
               (15, -27), (12, -18), (9, -1), (9, 4), (-8, 4), (-13, 8)],
    "Eurasia": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57),
                (10, 59), (18, 56), (21, 55), (24, 59), (30, 60), (30, 65),
                (35, 68), (45, 68), (55, 70), (70, 73), (80, 73), (90, 75),
                (100, 77), (110, 74), (120, 73), (130, 72), (140, 72),
                (150, 70), (160, 70), (170, 67), (178, 65), (178, 62),
                (170, 60), (162, 56), (158, 52), (150, 59), (142, 55),
                (140, 50), (135, 43), (130, 42), (127, 40), (122, 38),
                (120, 32), (115, 23), (110, 20), (105, 10), (100, 8),
                (98, 12), (95, 16), (90, 22), (85, 20), (80, 15), (77, 8),
                (75, 12), (72, 20), (68, 23), (62, 25), (58, 26), (55, 26),
                (52, 28), (50, 29), (48, 30), (44, 29), (40, 32), (36, 36),
                (30, 36), (26, 38), (23, 36), (19, 40), (15, 44), (12, 44),
                (8, 44), (3, 43), (-2, 37), (-9, 37)],
    "Australia": [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32),
                  (130, -32), (135, -35), (140, -38), (145, -38), (150, -37),
                  (153, -32), (153, -27), (150, -22), (146, -19), (142, -11),
                  (137, -12), (132, -12), (130, -13), (126, -14), (122, -17),
                  (118, -20)],
    "UK": [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
           (-3, 50)],
    "Japan": [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (141, 39),
              (141, 42), (143, 44), (145, 44), (143, 42), (141, 39), (139, 36),
              (136, 34), (133, 33)],
    "Madagascar": [(43, -12), (47, -15), (50, -16), (50, -20), (47, -25),
                   (44, -25), (43, -20)],
    "New Zealand": [(167, -45), (170, -42), (173, -40), (175, -38), (177, -38),
                    (174, -41), (172, -43), (168, -46)],
}
for poly in LAND.values():
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=(120, 140, 110))

# pins: (card number, lon, lat, label dx, label dy) — offsets fan the clusters
# Gulf knot (Doha/Riyadh/Abu Dhabi/Reko Diq) and Europe knot (Kyiv/Zaporizhzhia/
# Gaza/Athens) are spread wide so no two numbered circles touch.
PINS = [
    (1, 30.5, 50.4, -44, -30),    # Kyiv — up-left of the Europe pair
    (2, -97.8, 31.1, -8, 26),     # Fort Hood — below, clear of the US
    (3, 62.5, 29.0, 44, 30),      # Reko Diq — down-right into the Arabian Sea
    (4, -16.6, 13.5, -10, 22),    # Gambia — below West Africa
    (5, 51.5, 25.3, 34, -34),     # Doha — up-right, clear of the Gulf knot
    (6, 34.5, 31.5, -56, -10),    # Gaza — left over the Med
    (7, 46.7, 24.6, -10, 36),     # Riyadh — below the Gulf knot
    (8, 54.4, 24.5, 52, -6),      # Abu Dhabi — right, into the sea
    (9, -0.1, 51.5, -34, -22),    # London — up-left over the Atlantic
    (10, 23.7, 38.0, -52, 20),    # Athens — left and down over the Med
    (11, 35.2, 47.8, 38, -28),    # Zaporizhzhia — up-right of Kyiv
    (12, -68.1, -16.5, -34, 16),  # La Paz — left over the Pacific
    (13, -69.7, 9.0, -30, -20),   # Guanare — up-left over the Caribbean
]
for num, lon, lat, dx, dy in PINS:
    px, py = proj(lon, lat)
    lx, ly = px + dx, py + dy
    d.line([(px, py), (lx, ly)], fill=INK, width=1)
    d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
    d.ellipse([lx - 9, ly - 9, lx + 9, ly + 9], fill=RED, outline=(255, 255, 255),
              width=1)
    d.text((lx, ly), str(num), font=SANS_B(10), fill=(255, 255, 255), anchor="mm")

# map key, right of the map
d.text((KEY_X, 710), "PIN KEY", font=SANS_B(11), fill=INK)
KEY = [
    (1, "Ukraine strikes"), (2, "Fort Hood execution"), (3, "Reko Diq siege"),
    (4, "Gambia votes"), (5, "Doha Forum"), (6, "Gaza tent floods"),
    (7, "Missile over Riyadh"), (8, "Hadjar pole, F1"), (9, "Chelsea 3–0"),
    (10, "Greece cyber-attack"), (11, "Zaporizhzhia power"),
    (12, "Bolivia strike"), (13, "Machado stoned"),
]
ky = MAP_Y + 2
for num, name in KEY:
    d.ellipse([KEY_X, ky, KEY_X + 13, ky + 13], fill=RED)
    d.text((KEY_X + 6.5, ky + 6.5), str(num), font=SANS_B(8),
           fill=(255, 255, 255), anchor="mm")
    d.text((KEY_X + 18, ky + 1), name, font=SANS(9), fill=INK)
    ky += 10

# ============================================================ UTC TIMELINE
TY0 = 858
d.rectangle([MX, TY0, W - MX, TY0 + 20], fill=(238, 232, 218))
d.text((MX + 8, TY0 + 4), "THE DAY IN UTC", font=SANS_B(9), fill=RED)
TL = [
    ("03:00", "ZNPP ceasefire begins"),
    ("07:00", "Gaza storm ends"),
    ("~15:00", "Hadjar takes F1 pole"),
    ("17:00", "Gambia polls close"),
    ("19:17", "Hasan pronounced dead"),
    ("~23:48", "Reko Diq op ends"),
]
tx = MX + 108
for t, label in TL:
    d.text((tx, TY0 + 4), t, font=SANS_B(9), fill=INK)
    tx += d.textlength(t, font=SANS_B(9)) + 4
    d.text((tx, TY0 + 4), label, font=SANS(9), fill=MUTED)
    tx += d.textlength(label, font=SANS(9)) + 14
    if t != TL[-1][0]:
        d.text((tx - 8, TY0 + 4), "·", font=SANS_B(9), fill=RED)

# ============================================================ IN BRIEF DIGEST
DY0 = 886
d.text((MX, DY0), "IN BRIEF — 17 MORE", font=SANS_B(11), fill=INK)
DIGEST = [
    ("Odisha hooch toll reaches 33; 65 arrested in crackdown.", "Sambad"),
    ("Mangione asks judge for max 25 years; apologises to family.", "CNN"),
    ("Guterres: keep Hormuz open, under international law.", "Al Jazeera"),
    ("Brentford 1–1 Man City — Thiago 88′ cancels Haaland pen.", "Reuters"),
    ("Hegseth hails execution at Reagan Forum: “Justice.”", "USA Today"),
    ("Houthis threaten Faisaliah Tower and Aramco HQ.", "IANS"),
    ("Australia heatwave, day two; high fire danger in SE.", "Reuters"),
    ("Army filmed the execution, U.S. official says.", "USA Today"),
    ("F1 constructors dead level: Red Bull & McLaren on 456.", "Autosport"),
    ("Hanukkah's first full day; second candle lit Sat. night.", "Calendar"),
    ("India rejects Pakistan claim over Reko Diq attack.", "IBNS"),
    ("SpiceJet grounds all flights, 5–10 Dec, amid cash crisis.", "NE Herald"),
    ("Gagan Narang elected Indian Olympic Association president.", "Indoreads"),
    ("Japan scrambles jets as Russian helicopter nears Senkakus.", "Japan Times"),
    ("Pope Leo hosts Concert with the Poor; 8,000 attend.", "Vatican News"),
    ("Gambia counts the marbles; result expected Sunday.", "AP"),
    ("MI6 chief warns of AI “cognitive warfare” at Doha.", "CNN"),
]
# two columns, 9 + 8 rows
col_w = 300
for i, (txt, src) in enumerate(DIGEST):
    col = i // 9
    row = i % 9
    x = MX + col * (col_w + 8)
    y = DY0 + 16 + row * 12
    d.text((x, y), "▪", font=SANS_B(9), fill=RED)
    d.text((x + 10, y), txt, font=SANS(9), fill=INK)
    d.text((x + 10 + d.textlength(txt, font=SANS(9)) + 4, y),
           "(" + src + ")", font=SANS(8), fill=MUTED)

# ============================================================ DATE CHECK
DX0 = 664
d.rectangle([DX0, DY0, W - MX, DY0 + 118], fill=(255, 252, 240),
            outline=GOLD, width=1)
d.text((DX0 + 8, DY0 + 5), "DATE CHECK — LEFT OUT ON PURPOSE",
       font=SANS_B(10), fill=GOLD)
d.text((DX0 + 8, DY0 + 19),
       "These happened on another day, so they are NOT on this page:",
       font=SANS(9), fill=MUTED)
EXCLUDED = [
    "F-16 down near Hormuz — Fri 4 Dec",
    "Fujian tunnel fire, 26 dead — Fri 4 Dec",
    "Sarov blast kills 5 — Wed 3 Dec",
    "Havana leaflet plane — Fri 4 Dec",
    "Shiveluch eruption — Fri 4 Dec",
    "Nepal: 3,915 flood missing dead — Thu 3 Dec",
    "Bolton jailed 6 months — Fri 4 Dec",
    "Kim–Xi meeting, Beijing — Wed 3 Dec",
    "Abby Choi verdicts — Fri 4 Dec",
    "Chess World Ch. Game 9 draw — Fri 4 Dec",
    "Georgia 34–17 Texas — ended Sun 00:43 UTC",
]
ey = DY0 + 26
for item in EXCLUDED:
    d.text((DX0 + 8, ey), "✕ " + item, font=SANS(8), fill=INK)
    ey += 8

# ============================================================ FOOTER
rule_h(MX, W - MX, 1012, fill=INK, width=2)
d.text((MX, 1015),
       "HOW SURE ARE WE?  OFFICIAL = govt/agency  ·  CONFIRMED = several outlets  ·  "
       "REPORTED = one source  ·  CLAIM = unverified",
       font=SANS(8), fill=MUTED)
d.text((W - MX - d.textlength("Sources: Reuters · AP · BBC · QNA · IAEA · F1 · more inside",
                              font=SANS(9)), 1015),
       "Sources: Reuters · AP · BBC · QNA · IAEA · F1 · more inside",
       font=SANS(9), fill=MUTED)

img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")

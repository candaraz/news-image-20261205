#!/usr/bin/env python3
"""news-image-20261205 v5 — one-page front page for Saturday 5 December 2026.

Drawn with Pillow into entry.png (1024x1024). No network, no clock, no
randomness: the same script always paints the same bytes.

v5 is a presentation rebuild of the v4 page. The 30 stories, the big-3, the
10 small cards, the six hard numbers, the UTC timeline and the date-check
list are unchanged. What changed, after reading the round-4 winners with
my own eyes: the DATE is now the largest type on the page (the brand name
is a small kicker only); every pictured scene is a drawn place with
buildings, streets, people or vehicles instead of a flat icon; the map
panel lost its crowded key list; the digest is numbered, two columns,
with a source on every line.
"""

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
NAVY = (24, 42, 74)
NAVY_DK = (16, 28, 52)
GOLD = (212, 168, 60)
GOLD_DK = (150, 112, 20)
SKY_DUSK = (44, 58, 104)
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

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, fnt, width):
    """Greedy word wrap; returns the lines that fit `width` px."""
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


def text_lines(x, y, lines, fnt, fill=INK, leading=None):
    """Draw lines top-down; returns y just below the last line."""
    lh = leading if leading is not None else int(fnt.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def chip(x, y, label, color, size=9):
    """Status chip: filled rounded rect + white bold label. Returns right edge."""
    fnt = SANS_B(size)
    tw = d.textlength(label, font=fnt)
    w_ = int(tw) + 12
    h_ = size + 5
    d.rounded_rectangle([x, y, x + w_, y + h_], radius=3, fill=color)
    d.text((x + 6, y + 2), label, font=fnt, fill=(255, 255, 255))
    return x + w_


def scene_tag(x1, y, label, size=10):
    """Red tag chip pinned to the top-right corner of a scene (right edge x1)."""
    fnt = SANS_B(size)
    tw = d.textlength(label, font=fnt)
    w_ = int(tw) + 12
    h_ = size + 6
    d.rounded_rectangle([x1 - w_, y, x1, y + h_], radius=3, fill=RED)
    d.text((x1 - w_ + 6, y + 2), label, font=fnt, fill=(255, 255, 255))


def num_badge(x, y, num, r=10, size=11, fill=RED):
    """Numbered circle; the digit is centred with an anchor."""
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=fill, outline=(255, 255, 255), width=1)
    d.text((x + r, y + r), str(num), font=SANS_B(size),
           fill=(255, 255, 255), anchor="mm")


def rule_h(x0, x1, y, fill=RULE, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def card_frame(x0, y0, x1, y1, fill=CARD_BG):
    d.rounded_rectangle([x0, y0, x1, y1], radius=4, fill=fill, outline=RULE, width=1)

# ============================================================ TOP LINE + MASTHEAD
# The date is the largest type on the page. The brand is a small kicker.
MX = 24                      # side margin
CW = W - 2 * MX              # content width = 976
top_left = "THE WORLD IN ONE DAY  ·  EVERY STORY HAPPENED OR WAS FIRST REPORTED ON SAT 5 DEC 2026"
top_right = "THE SATURDAY WORLD  ·  EST. 2026"
d.text((MX, 7), top_left, font=SANS_B(9), fill=INK)
d.text((W - MX - d.textlength(top_right, font=SANS_B(9)), 7),
       top_right, font=SANS_B(9), fill=MUTED)

MAST_Y0, MAST_Y1 = 20, 118
d.rectangle([MX, MAST_Y0, W - MX, MAST_Y1], fill=NAVY)
d.text((MX + 12, 32), "Saturday ", font=SERIF_B(46), fill=(255, 255, 255))
d.text((MX + 12 + d.textlength("Saturday ", font=SERIF_B(46)), 32),
       "5 December 2026", font=SERIF_B(46), fill=GOLD)
sub = "Russian strikes kill 12 in Ukraine   ·   Pakistan mine siege ends   ·   Fort Hood gunman executed"
d.text((MX + 12, 90), sub, font=SANS(13), fill=(225, 230, 240))
# right-hand story-count box
BX0, BX1 = 762, W - MX - 2
d.rounded_rectangle([BX0, MAST_Y0 + 10, BX1, MAST_Y1 - 10], radius=4,
                    outline=GOLD, width=2)
d.text((BX0 + 14, MAST_Y0 + 16), "30 stories", font=SANS_B(22), fill=GOLD)
d.text((BX0 + 14, MAST_Y0 + 46), "6 continents  ·  13 pictured", font=SANS(11),
       fill=(255, 255, 255))
d.text((BX0 + 14, MAST_Y0 + 62), "every story dated 5 Dec", font=SANS(11),
       fill=(205, 216, 232))

# ============================================================ NUMBERS STRIP
# Six hard same-day numbers only: no cumulative tolls, no market trivia.
NY0, NY1 = 124, 164
d.text((MX, NY0 + 4), "Saturday", font=SANS_B(12), fill=RED)
d.text((MX, NY0 + 20), "in numbers", font=SANS_B(12), fill=RED)
NUMBERS = [
    ("12", "killed in Russian\nstrikes on Ukraine"),
    ("25 + 123", "cruise missiles &\ndrones fired at Ukraine"),
    ("7", "candidates on\nGambia's ballot"),
    ("11,130", "tents flooded in Gaza's\nSaturday storm"),
    ("1961", "last U.S. military\nexecution before today"),
    ("33", "dead in Odisha hooch\ntragedy; toll updated Sat"),
]
cell_x0 = MX + 92
cell_w = (W - MX - cell_x0) / 6
for i, (num, cap) in enumerate(NUMBERS):
    cx = cell_x0 + i * cell_w
    if i:
        d.line([(cx - 6, NY0 + 4), (cx - 6, NY1 - 4)], fill=RULE, width=1)
    nf = SANS_B(20 if len(num) <= 6 else 16)
    d.text((cx, NY0 + 2), num, font=nf, fill=RED)
    text_lines(cx, NY0 + 24, cap.split("\n"), SANS(8.5),
               fill=MUTED, leading=10)

# ============================================================ UTC TIMELINE
# Times above the line, labels below it, dots on the line.
TL_Y0 = 172
d.text((MX, TL_Y0 + 8), "The day", font=SANS_B(10), fill=RED)
d.text((MX, TL_Y0 + 20), "in UTC", font=SANS_B(10), fill=RED)
TL = [
    ("03:00", "ZNPP ceasefire"),
    ("07:00", "Gaza storm ends"),
    ("~15:00", "Hadjar F1 pole"),
    ("17:00", "Gambia polls close"),
    ("19:17", "Hasan pronounced dead"),
    ("~23:48", "Reko Diq op ends"),
]
tl_x0, tl_x1 = MX + 92, W - MX
d.line([(tl_x0, TL_Y0 + 18), (tl_x1, TL_Y0 + 18)], fill=INK, width=2)
slot_w = (tl_x1 - tl_x0) / 6
for i, (t, label) in enumerate(TL):
    cx = tl_x0 + (i + 0.5) * slot_w
    d.ellipse([cx - 4, TL_Y0 + 14, cx + 4, TL_Y0 + 22], fill=RED)
    tf = SANS_B(9)
    d.text((cx - d.textlength(t, font=tf) / 2, TL_Y0), t, font=tf, fill=INK)
    lf = SANS(8.5)
    d.text((cx - d.textlength(label, font=lf) / 2, TL_Y0 + 24), label,
           font=lf, fill=MUTED)

# ============================================================ BIG 3 SCENES
# Every scene is a drawn place: sky, buildings, streets, people, vehicles.
def scene_ukraine(x0, y0, w_, h_):
    """Kyiv at night under attack: dusk-blue sky, a lit skyline, the Kaniv
    dam, a power pylon, a strike glow. Bright enough to read — no mud."""
    bands = [(52, 66, 118), (44, 56, 102), (36, 46, 86), (30, 38, 72)]
    bh = h_ / len(bands)
    for i, c in enumerate(bands):
        d.rectangle([x0, y0 + i * bh, x0 + w_, y0 + (i + 1) * bh], fill=c)
    # stars
    for sx, sy in [(14, 10), (48, 22), (92, 8), (150, 18), (196, 10),
                   (240, 20), (282, 12), (120, 30), (210, 32)]:
        d.ellipse([x0 + sx, y0 + sy, x0 + sx + 2, y0 + sy + 2], fill=(230, 230, 210))
    # strike glow, upper right, with a smoke column
    d.ellipse([x0 + w_ - 92, y0 + 14, x0 + w_ - 36, y0 + 52], fill=(210, 110, 30))
    d.ellipse([x0 + w_ - 80, y0 + 22, x0 + w_ - 48, y0 + 46], fill=(240, 160, 50))
    d.ellipse([x0 + w_ - 72, y0 + 28, x0 + w_ - 56, y0 + 42], fill=(255, 210, 100))
    d.ellipse([x0 + w_ - 66, y0 + 2, x0 + w_ - 46, y0 + 18], fill=(90, 80, 90))
    d.ellipse([x0 + w_ - 58, y0 - 4, x0 + w_ - 42, y0 + 10], fill=(110, 100, 110))
    base = y0 + h_
    # back skyline, then a nearer row; lit windows in a fixed pattern
    back = [(0, 30, 44), (30, 24, 60), (54, 36, 40), (90, 28, 54),
            (118, 34, 46), (152, 26, 62), (178, 38, 42), (216, 28, 56),
            (244, 32, 48), (276, 26, 58)]
    for bx, bw, bhgt in back:
        d.rectangle([x0 + bx, base - bhgt, x0 + bx + bw, base - 26], fill=(22, 28, 58))
    front = [(6, 40, 30), (52, 34, 36), (92, 44, 28), (142, 36, 34),
             (184, 42, 30), (232, 38, 36), (276, 36, 28)]
    for bx, bw, bhgt in front:
        d.rectangle([x0 + bx, base - bhgt, x0 + bx + bw, base - 26], fill=(34, 42, 78))
    # lit windows: warm squares, deterministic pattern
    for k, (bx, bw, bhgt) in enumerate(back + front):
        for r_ in range(4):
            for c_ in range(max(1, bw // 10)):
                if (k * 5 + r_ * 3 + c_ * 7) % 4 < 2:
                    wx = x0 + bx + 4 + c_ * 10
                    wy = base - bhgt + 5 + r_ * 8
                    if wx + 4 < x0 + bx + bw - 2 and wy < base - 28:
                        d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 190, 80))
    # Kaniv dam across the river at the foot of the city
    d.rectangle([x0, base - 26, x0 + w_, base - 20], fill=(16, 20, 44))
    for dx in range(0, int(w_), 14):
        d.rectangle([x0 + dx, base - 26, x0 + dx + 6, base - 20], fill=(70, 80, 120))
    d.rectangle([x0, base - 20, x0 + w_, base], fill=(58, 78, 110))
    d.line([(x0, base - 10), (x0 + w_, base - 10)], fill=(120, 150, 190), width=1)
    # power pylon, foreground left, pale steel so it reads against the dusk
    px = x0 + 30
    d.polygon([(px, base - 92), (px + 16, base - 92), (px + 12, base - 26),
               (px + 4, base - 26)], fill=(120, 128, 165))
    d.line([(px - 14, base - 84), (px + 30, base - 84)], fill=(120, 128, 165), width=3)
    d.line([(px - 9, base - 66), (px + 25, base - 66)], fill=(120, 128, 165), width=3)
    d.ellipse([px + 5, base - 96, px + 11, base - 90], fill=(255, 80, 60))
    d.line([(px - 14, base - 84), (x0, base - 80)], fill=(90, 96, 130), width=1)
    d.line([(px + 30, base - 84), (x0 + w_, base - 88)], fill=(90, 96, 130), width=1)
    # searchlight beams
    d.polygon([(x0 + 200, base - 26), (x0 + 224, base - 26), (x0 + 292, y0 + 4),
               (x0 + 306, y0 + 4)], fill=(90, 100, 145))
    d.polygon([(x0 + 120, base - 26), (x0 + 136, base - 26), (x0 + 100, y0 + 16),
               (x0 + 112, y0 + 16)], fill=(80, 90, 130))


def scene_forthood(x0, y0, w_, h_):
    """Fort Hood at dawn: flag at half-mast, barracks block with lit
    windows, gate wall and sign, a road in front."""
    bands = [(250, 190, 120), (240, 160, 100), (225, 130, 95), (200, 110, 95),
             (170, 95, 95), (140, 85, 95)]
    bh = h_ / len(bands)
    for i, c in enumerate(bands):
        d.rectangle([x0, y0 + i * bh, x0 + w_, y0 + (i + 1) * bh], fill=c)
    d.ellipse([x0 + w_ - 64, y0 + 8, x0 + w_ - 28, y0 + 44], fill=(255, 225, 150))
    base = y0 + h_
    # barracks block, left, with a lit window row
    d.rectangle([x0, y0 + 52, x0 + 132, base - 26], fill=(120, 100, 80))
    d.rectangle([x0, y0 + 52, x0 + 132, y0 + 58], fill=(90, 74, 58))
    for wx in range(8, 124, 16):
        lit = (wx // 16) % 3 != 2
        d.rectangle([x0 + wx, y0 + 64, x0 + wx + 9, y0 + 74],
                    fill=(255, 210, 120) if lit else (70, 60, 50))
    # flag pole + flag at half-mast
    fx = x0 + 152
    d.rectangle([fx, y0 + 10, fx + 4, base - 26], fill=(60, 60, 60))
    d.ellipse([fx - 1, y0 + 6, fx + 5, y0 + 12], fill=(200, 180, 60))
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
    # low stone wall, gate sign, road
    d.rectangle([x0, base - 26, x0 + w_, base], fill=(96, 90, 82))
    d.rectangle([x0 + 196, base - 54, x0 + w_ - 12, base - 26], fill=(70, 66, 60))
    d.text((x0 + 204, base - 52), "FORT HOOD", font=SANS_B(15), fill=(240, 235, 220))
    d.text((x0 + 204, base - 35), "TEXAS  ·  EST. 1942", font=SANS(8),
           fill=(210, 205, 195))


def scene_rekodiq(x0, y0, w_, h_):
    """Reko Diq at dusk: desert mine site — headframe, open pit, site
    buildings, a convoy truck kicking up dust."""
    sky = [(232, 190, 130), (224, 170, 110), (210, 150, 95), (195, 135, 90)]
    bh = h_ * 0.55 / len(sky)
    for i, c in enumerate(sky):
        d.rectangle([x0, y0 + i * bh, x0 + w_, y0 + (i + 1) * bh], fill=c)
    d.polygon([(x0, y0 + 66), (x0 + 60, y0 + 30), (x0 + 120, y0 + 58),
               (x0 + 180, y0 + 26), (x0 + 240, y0 + 56), (x0 + w_, y0 + 40),
               (x0 + w_, y0 + 76), (x0, y0 + 76)], fill=(150, 105, 70))
    d.rectangle([x0, y0 + 76, x0 + w_, y0 + h_], fill=(196, 148, 92))
    # open pit, terraced
    d.polygon([(x0 + 190, y0 + 78), (x0 + w_ - 8, y0 + 78), (x0 + w_ - 26, y0 + h_ - 6),
               (x0 + 208, y0 + h_ - 6)], fill=(120, 84, 56))
    d.polygon([(x0 + 200, y0 + 92), (x0 + w_ - 12, y0 + 92), (x0 + w_ - 20, y0 + h_ - 16),
               (x0 + 206, y0 + h_ - 16)], fill=(100, 68, 44))
    # headframe tower
    hx = x0 + 96
    d.polygon([(hx - 26, y0 + h_ - 8), (hx - 12, y0 + 26), (hx + 12, y0 + 26),
               (hx + 26, y0 + h_ - 8)], fill=(110, 88, 66))
    d.rectangle([hx - 14, y0 + 18, hx + 14, y0 + 30], fill=(110, 88, 66))
    d.line([(hx - 12, y0 + 30), (hx + 60, y0 + 78)], fill=(60, 46, 36), width=2)
    # site buildings with lit windows, right of the tower
    d.rectangle([x0 + 128, y0 + 62, x0 + 176, y0 + 76], fill=(140, 105, 70))
    for wx in (134, 146, 158, 168):
        d.rectangle([x0 + wx, y0 + 66, x0 + wx + 6, y0 + 72], fill=(255, 205, 110))
    d.rectangle([x0 + 128, y0 + 58, x0 + 176, y0 + 62], fill=(110, 82, 54))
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
    dict(num=1, tag="12 KILLED", kicker="UKRAINE  ·  WAR", scene=scene_ukraine,
         head="Russian strikes kill 12 in Ukraine",
         detail="25 missiles and 123 drones overnight; Kaniv dam hit, Pryluky left without power.",
         why="Why it matters: the grid war grinds on — winter blackouts are now the weapon.",
         chip="CONFIRMED", color=CHIP_CONFIRMED, src="Reuters"),
    dict(num=2, tag="FIRST SINCE 1961", kicker="UNITED STATES  ·  JUSTICE",
         scene=scene_forthood,
         head="Firing squad executes Fort Hood gunman",
         detail="Nidal Hasan pronounced dead 1:17 p.m. CT — first U.S. military execution since 1961.",
         why="Why it matters: first firing squad since WWII ends a 17-year wait for the 2009 victims.",
         chip="OFFICIAL", color=CHIP_OFFICIAL, src="AP / U.S. Army"),
    dict(num=3, tag="8 HOSTAGES DEAD", kicker="PAKISTAN  ·  SIEGE", scene=scene_rekodiq,
         head="Reko Diq siege ends, 8 hostages dead",
         detail="Operation ends Saturday night; 7 attackers dead, 1 soldier dead, 1,000+ evacuated.",
         why="Why it matters: deadliest attack yet on Pakistan's flagship copper-gold mine.",
         chip="OFFICIAL", color=CHIP_OFFICIAL, src="AP"),
]
BY0, BY1 = 212, 448
bw = (CW - 2 * 10) / 3
for i, c in enumerate(BIG3):
    x0 = MX + i * (bw + 10)
    x1 = x0 + bw
    card_frame(x0, BY0, x1, BY1)
    c["scene"](x0 + 8, BY0 + 8, bw - 16, 92)
    num_badge(x0 + 12, BY0 + 12, c["num"])
    scene_tag(x1 - 8, BY0 + 12, c["tag"])
    d.text((x0 + 10, BY0 + 106), c["kicker"], font=SANS_B(10), fill=RED)
    text_lines(x0 + 10, BY0 + 120, wrap(c["head"], SERIF_B(16), bw - 20),
               SERIF_B(16), leading=18)
    text_lines(x0 + 10, BY0 + 159, wrap(c["detail"], SANS(10), bw - 20),
               SANS(10), leading=11.5)
    text_lines(x0 + 10, BY0 + 185, wrap(c["why"], SANS(9), bw - 20), SANS(9),
               fill=MUTED, leading=11)
    cy = BY1 - 20
    chip(x0 + 10, cy, c["chip"], c["color"])
    src = "Source: " + c["src"]
    d.text((x1 - 10 - d.textlength(src, font=SANS(9)), cy + 2), src,
           font=SANS(9), fill=MUTED)

# ============================================================ SMALL CARD SCENES
# Small drawn places: a street, a skyline, a camp, a pitch — never a lone icon.
def sc_gambia(x0, y0, w_, h_):
    """Marble voting in The Gambia: drums in a row, coloured marbles, a
    queue of voters under a pale sky."""
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(238, 226, 196))
    d.rectangle([x0, y0 + h_ - 10, x0 + w_, y0 + h_], fill=(170, 128, 72))
    # three voting drums
    for dx, col in [(18, (176, 30, 30)), (72, (31, 58, 95)), (126, (176, 138, 28))]:
        d.rectangle([x0 + dx, y0 + 16, x0 + dx + 30, y0 + h_ - 10], fill=(120, 80, 40))
        d.ellipse([x0 + dx - 3, y0 + 12, x0 + dx + 33, y0 + 20], fill=(90, 60, 28))
        d.ellipse([x0 + dx + 11, y0 + 4, x0 + dx + 19, y0 + 12], fill=col)
    # voters queuing, simple figures
    for vx in (52, 108, 162):
        d.ellipse([x0 + vx - 3, y0 + 2, x0 + vx + 3, y0 + 8], fill=(60, 45, 35))
        d.rectangle([x0 + vx - 3, y0 + 8, x0 + vx + 3, y0 + 16], fill=(80, 60, 45))


def sc_doha(x0, y0, w_, h_):
    """Doha Corniche: towers along the bay, a golden dome, flags, water."""
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(205, 220, 232))
    d.rectangle([x0, y0 + h_ - 8, x0 + w_, y0 + h_], fill=(110, 150, 180))
    for bx, bw, bh in [(6, 14, 24), (24, 12, 32), (40, 16, 20), (60, 12, 28),
                       (104, 14, 22), (122, 16, 34), (142, 12, 18), (158, 14, 26)]:
        d.rectangle([x0 + bx, y0 + h_ - 8 - bh, x0 + bx + bw, y0 + h_ - 8],
                    fill=(70, 90, 115))
        for wy in range(int(y0 + h_ - 8 - bh + 4), int(y0 + h_ - 10), 7):
            d.rectangle([x0 + bx + 3, wy, x0 + bx + 6, wy + 3], fill=(255, 210, 120))
    # golden dome + flags in the middle gap
    d.pieslice([x0 + 76, y0 + 6, x0 + 100, y0 + 26], 180, 360, fill=(176, 138, 28))
    d.rectangle([x0 + 74, y0 + 26, x0 + 102, y0 + h_ - 8], fill=(200, 190, 170))
    for fx in (80, 90):
        d.line([(x0 + fx, y0 + 26), (x0 + fx, y0 + 12)], fill=(60, 60, 60), width=1)
        d.polygon([(x0 + fx, y0 + 12), (x0 + fx + 8, y0 + 15), (x0 + fx, y0 + 18)],
                  fill=(140, 30, 50))


def sc_gaza(x0, y0, w_, h_):
    """Flooded tent camp in Gaza: white tents in a row, rain, water
    reflections on the ground."""
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(150, 165, 180))
    d.rectangle([x0, y0 + h_ - 10, x0 + w_, y0 + h_], fill=(90, 110, 130))
    for tx in (8, 56, 104, 148):
        d.polygon([(x0 + tx, y0 + 18), (x0 + tx + 14, y0 + 4),
                   (x0 + tx + 28, y0 + 18)], fill=(240, 235, 220))
        d.rectangle([x0 + tx, y0 + 18, x0 + tx + 28, y0 + h_ - 10],
                    fill=(210, 200, 180))
        d.rectangle([x0 + tx + 4, y0 + h_ - 16, x0 + tx + 24, y0 + h_ - 12],
                    fill=(150, 170, 190))
    # rain streaks
    for rx, ry in [(30, 2), (80, 8), (130, 2), (160, 10), (55, 14), (110, 0)]:
        d.line([(x0 + rx, y0 + ry), (x0 + rx - 3, y0 + ry + 7)], fill=(230, 240, 250),
               width=2)


def sc_riyadh(x0, y0, w_, h_):
    """Night over Riyadh: interceptor arc and burst, city towers with
    lit windows below."""
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(24, 30, 52))
    d.arc([x0 + 6, y0 - 26, x0 + w_ - 6, y0 + h_ + 8], 205, 335,
          fill=(255, 200, 80), width=4)
    cx, cy = x0 + w_ - 40, y0 + 12
    for dx, dy in [(0, -11), (9, -6), (11, 5), (0, 11), (-11, 5), (-9, -6)]:
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=(255, 220, 120), width=3)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 240, 180))
    # towers with lit windows
    for bx, bw, bh in [(8, 14, 16), (28, 12, 22), (52, 16, 14), (76, 12, 20),
                       (100, 14, 18), (124, 12, 24), (146, 16, 15)]:
        d.rectangle([x0 + bx, y0 + h_ - bh, x0 + bx + bw, y0 + h_], fill=(60, 70, 100))
        for wy in range(int(y0 + h_ - bh + 3), int(y0 + h_ - 3), 6):
            if (bx + wy) % 11 < 5:
                d.rectangle([x0 + bx + 3, wy, x0 + bx + 6, wy + 3], fill=(255, 205, 100))


def sc_f1(x0, y0, w_, h_):
    """Abu Dhabi finale: floodlit track, red car, chequered flag, a
    grandstand with a crowd."""
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(48, 52, 72))
    # grandstand with crowd dots
    d.rectangle([x0, y0 + 2, x0 + w_, y0 + 14], fill=(90, 90, 100))
    for gx in range(6, int(w_) - 4, 8):
        d.ellipse([x0 + gx, y0 + 5, x0 + gx + 4, y0 + 9],
                  fill=((220, 220, 220) if (gx // 8) % 3 else (255, 200, 80)))
    d.rectangle([x0, y0 + h_ - 14, x0 + w_, y0 + h_], fill=(70, 70, 76))
    d.line([(x0, y0 + h_ - 14), (x0 + w_, y0 + h_ - 14)], fill=(255, 255, 255), width=2)
    for lx in (30, 90, 150):
        d.line([(x0 + lx, y0 + 14), (x0 + lx, y0 + h_ - 14)], fill=(200, 200, 200),
               width=1)
        d.ellipse([x0 + lx - 3, y0 + 14, x0 + lx + 3, y0 + 20], fill=(255, 240, 180))
    # red car
    d.polygon([(x0 + 56, y0 + 24), (x0 + 116, y0 + 24), (x0 + 126, y0 + 32),
               (x0 + 50, y0 + 32)], fill=(176, 30, 30))
    d.rectangle([x0 + 76, y0 + 16, x0 + 96, y0 + 24], fill=(120, 20, 20))
    d.ellipse([x0 + 64, y0 + 30, x0 + 76, y0 + 42], fill=(20, 20, 20))
    d.ellipse([x0 + 106, y0 + 30, x0 + 118, y0 + 42], fill=(20, 20, 20))
    # chequered flag
    for r in range(3):
        for c_ in range(3):
            col = (255, 255, 255) if (r + c_) % 2 == 0 else (20, 20, 20)
            d.rectangle([x0 + 140 + c_ * 7, y0 + 16 + r * 7,
                         x0 + 147 + c_ * 7, y0 + 23 + r * 7], fill=col)
    d.line([(x0 + 140, y0 + 16), (x0 + 140, y0 + 40)], fill=(200, 200, 200), width=2)


def sc_chelsea(x0, y0, w_, h_):
    """Stamford Bridge: green pitch, white lines, a goal, the ball,
    two players chasing it."""
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(34, 130, 62))
    d.rectangle([x0, y0 + h_ - 8, x0 + w_, y0 + h_], fill=(24, 100, 48))
    d.line([(x0 + w_ // 2, y0), (x0 + w_ // 2, y0 + h_)], fill=(255, 255, 255), width=1)
    d.ellipse([x0 + w_ // 2 - 10, y0 + h_ // 2 - 8, x0 + w_ // 2 + 10,
               y0 + h_ // 2 + 8], outline=(255, 255, 255), width=1)
    # goal, left
    d.rectangle([x0 + 8, y0 + 8, x0 + 52, y0 + h_ - 8], outline=(255, 255, 255), width=2)
    for gx in range(16, 48, 10):
        d.line([(x0 + gx, y0 + 9), (x0 + gx, y0 + h_ - 9)], fill=(220, 240, 225), width=1)
    # ball + two players
    d.ellipse([x0 + 96, y0 + 18, x0 + 104, y0 + 26], fill=(255, 255, 255))
    for px, col in [(70, (20, 60, 160)), (124, (200, 30, 30))]:
        d.ellipse([x0 + px - 3, y0 + 8, x0 + px + 3, y0 + 14], fill=(210, 170, 140))
        d.rectangle([x0 + px - 4, y0 + 14, x0 + px + 4, y0 + 26], fill=col)
        d.rectangle([x0 + px - 4, y0 + 26, x0 + px - 1, y0 + 34], fill=(30, 30, 30))
        d.rectangle([x0 + px + 1, y0 + 26, x0 + px + 4, y0 + 34], fill=(30, 30, 30))


def sc_greece(x0, y0, w_, h_):
    """Athens tax office: white building with blue columns, a laptop
    with a warning triangle in front."""
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(215, 225, 235))
    d.rectangle([x0 + 20, y0 + 6, x0 + w_ - 20, y0 + 30], fill=(245, 245, 240))
    for cx in (30, 52, 74, 96, 118, 140):
        d.rectangle([x0 + cx, y0 + 10, x0 + cx + 7, y0 + 30], fill=(31, 58, 95))
    d.polygon([(x0 + 20, y0 + 6), (x0 + w_ // 2, y0 - 2), (x0 + w_ - 20, y0 + 6)],
              fill=(31, 58, 95))
    # laptop with warning triangle, foreground
    d.rectangle([x0 + 62, y0 + 26, x0 + 116, y0 + 40], fill=(40, 50, 70))
    d.rectangle([x0 + 56, y0 + 40, x0 + 122, y0 + 43], fill=(90, 100, 115))
    d.polygon([(x0 + 89, y0 + 28), (x0 + 98, y0 + 38), (x0 + 80, y0 + 38)],
              fill=(255, 200, 40))
    d.text((x0 + 87, y0 + 32), "!", font=SANS_B(8), fill=(20, 20, 20))


def sc_znpp(x0, y0, w_, h_):
    """Zaporizhzhia: cooling towers by the river, a power line
    running across a pale sky."""
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(200, 210, 220))
    d.rectangle([x0, y0 + h_ - 8, x0 + w_, y0 + h_], fill=(120, 150, 180))
    for tx in (24, 72, 120):
        d.polygon([(x0 + tx, y0 + 8), (x0 + tx + 22, y0 + 8),
                   (x0 + tx + 18, y0 + h_ - 8), (x0 + tx + 4, y0 + h_ - 8)],
                  fill=(235, 235, 230))
        d.ellipse([x0 + tx - 2, y0 + 4, x0 + tx + 24, y0 + 12], fill=(205, 205, 200))
    d.line([(x0, y0 + 6), (x0 + w_, y0 + 2)], fill=(60, 60, 60), width=2)
    for lx in (20, 90, 160):
        d.line([(x0 + lx, y0 + 6), (x0 + lx, y0 + 14)], fill=(60, 60, 60), width=2)


def sc_bolivia(x0, y0, w_, h_):
    """Bolivian highlands: mountain road, a red truck, a striped
    blockade barrier."""
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(225, 205, 160))
    d.polygon([(x0, y0 + 16), (x0 + 50, y0), (x0 + 110, y0 + 14),
               (x0 + w_, y0 + 4), (x0 + w_, y0 + 20), (x0, y0 + 20)],
              fill=(150, 120, 90))
    d.rectangle([x0, y0 + h_ - 12, x0 + w_, y0 + h_], fill=(80, 75, 70))
    d.line([(x0, y0 + h_ - 6), (x0 + w_, y0 + h_ - 6)], fill=(240, 220, 60), width=2)
    # truck
    d.rectangle([x0 + 12, y0 + 18, x0 + 50, y0 + 30], fill=(150, 60, 40))
    d.rectangle([x0 + 50, y0 + 22, x0 + 62, y0 + 30], fill=(120, 50, 35))
    d.ellipse([x0 + 18, y0 + 30, x0 + 26, y0 + 38], fill=(30, 30, 30))
    d.ellipse([x0 + 50, y0 + 30, x0 + 58, y0 + 38], fill=(30, 30, 30))
    # striped barrier
    for i, col in enumerate([(255, 255, 255), (176, 30, 30)] * 3):
        d.rectangle([x0 + 96 + i * 10, y0 + 14, x0 + 106 + i * 10, y0 + 22], fill=col)
    d.line([(x0 + 96, y0 + 22), (x0 + 96, y0 + h_ - 12)], fill=(60, 60, 60), width=3)
    d.line([(x0 + 156, y0 + 22), (x0 + 156, y0 + h_ - 12)], fill=(60, 60, 60), width=3)


def sc_machado(x0, y0, w_, h_):
    """Western Venezuela: a street with low buildings, a two-car
    convoy, stones thrown in the air."""
    d.rectangle([x0, y0, x0 + w_, y0 + h_], fill=(220, 208, 186))
    for bx, bw, bh, col in [(0, 34, 20, (190, 170, 140)), (40, 28, 26, (170, 150, 120)),
                            (120, 30, 22, (190, 170, 140)), (154, 26, 28, (160, 140, 115))]:
        d.rectangle([x0 + bx, y0 + h_ - 12 - bh, x0 + bx + bw, y0 + h_ - 12], fill=col)
        d.rectangle([x0 + bx + 6, y0 + h_ - 12 - bh + 5, x0 + bx + 12,
                     y0 + h_ - 12 - bh + 11], fill=(90, 80, 70))
    d.rectangle([x0, y0 + h_ - 12, x0 + w_, y0 + h_], fill=(100, 95, 88))
    for cx in (16, 80):
        d.rectangle([x0 + cx, y0 + 22, x0 + cx + 52, y0 + 34], fill=(31, 58, 95))
        d.rectangle([x0 + cx + 12, y0 + 14, x0 + cx + 38, y0 + 22], fill=(31, 58, 95))
        d.ellipse([x0 + cx + 8, y0 + 32, x0 + cx + 16, y0 + 40], fill=(20, 20, 20))
        d.ellipse([x0 + cx + 36, y0 + 32, x0 + cx + 44, y0 + 40], fill=(20, 20, 20))
    for sx, sy in [(148, 6), (160, 12), (144, 16)]:
        d.ellipse([x0 + sx, y0 + sy, x0 + sx + 5, y0 + sy + 5], fill=(60, 55, 50))


SMALL = [
    dict(num=4, tag="MARBLE VOTE", scene=sc_gambia, kicker="THE GAMBIA  ·  VOTE",
         head="Gambia votes with marbles",
         detail="7 candidates; Barrow seeks a third term.",
         chip="CONFIRMED", color=CHIP_CONFIRMED, src="Reuters / AP"),
    dict(num=5, tag="FORUM OPENS", scene=sc_doha, kicker="QATAR  ·  DIPLOMACY",
         head="Doha Forum opens",
         detail="24th forum: “Redefining Global Trust”; Guterres takes the 2026 award.",
         chip="OFFICIAL", color=CHIP_OFFICIAL, src="QNA"),
    dict(num=6, tag="CAMPS FLOODED", scene=sc_gaza, kicker="GAZA  ·  AID",
         head="Gaza storms flood tent camps",
         detail="Third storm wave: 11,130 more tents flooded on Saturday.",
         chip="REPORTED", color=CHIP_REPORTED, src="Gaza Herald"),
    dict(num=7, tag="INTERCEPTED", scene=sc_riyadh, kicker="SAUDI ARABIA  ·  DEFENCE",
         head="Houthi missile downed over Riyadh",
         detail="Coalition intercepts a ballistic missile; Farasan pier hit, no injuries.",
         chip="OFFICIAL", color=CHIP_OFFICIAL, src="Reuters"),
    dict(num=8, tag="POLE", scene=sc_f1, kicker="ABU DHABI  ·  F1",
         head="Hadjar maiden F1 pole",
         detail="Abu Dhabi qualifying: 1:23.956, +0.117 over Antonelli.",
         chip="OFFICIAL", color=CHIP_OFFICIAL, src="Formula1.com"),
    dict(num=9, tag="CHE 3–0 LIV", scene=sc_chelsea, kicker="ENGLAND  ·  FOOTBALL",
         head="Chelsea beat 10-man Liverpool 3–0",
         detail="Caicedo 17′, Emegha 82′, Estevao 87′ at Stamford Bridge.",
         chip="CONFIRMED", color=CHIP_CONFIRMED, src="Reuters"),
    dict(num=10, tag="PORTAL DOWN", scene=sc_greece, kicker="GREECE  ·  CYBER",
         head="Greece tax portal down after cyber-attack",
         detail="myAADE offline ~3 hours Saturday; no sign personal data was exposed.",
         chip="CONFIRMED", color=CHIP_CONFIRMED, src="BBC"),
    dict(num=11, tag="BACK ON GRID", scene=sc_znpp, kicker="UKRAINE  ·  ENERGY",
         head="Zaporizhzhia power line restored",
         detail="9th IAEA ceasefire; plant back on the grid after 10 days on diesel.",
         chip="OFFICIAL", color=CHIP_OFFICIAL, src="IAEA"),
    dict(num=12, tag="DAY SIX", scene=sc_bolivia, kicker="BOLIVIA  ·  PROTEST",
         head="Bolivia diesel strike, day six",
         detail="Indefinite transport stoppage; talks stalled, roadblocks in three departments.",
         chip="REPORTED", color=CHIP_REPORTED, src="Reuters"),
    dict(num=13, tag="CONVOY HIT", scene=sc_machado, kicker="VENEZUELA  ·  POLITICS",
         head="Machado convoy stoned",
         detail="Stones and bottles in western Venezuela; no injuries reported.",
         chip="CONFIRMED", color=CHIP_CONFIRMED, src="Reuters"),
]
SY0 = 456
sw = (CW - 4 * 8) / 5
sh = 122
for r in range(2):
    for c_ in range(5):
        c = SMALL[r * 5 + c_]
        x0 = MX + c_ * (sw + 8)
        y0 = SY0 + r * (sh + 8)
        x1, y1 = x0 + sw, y0 + sh
        card_frame(x0, y0, x1, y1)
        c["scene"](x0 + 5, y0 + 5, sw - 10, 44)
        num_badge(x0 + 8, y0 + 8, c["num"], r=8, size=9, fill=NAVY)
        scene_tag(x1 - 5, y0 + 8, c["tag"], size=8)
        y = y0 + 53
        y = text_lines(x0 + 6, y, wrap(c["head"], SANS_B(10.5), sw - 12), SANS_B(10.5),
                       leading=12)
        y = text_lines(x0 + 6, y + 1, wrap(c["detail"], SANS(8.5), sw - 12), SANS(8.5),
                       leading=10)
        cy = y1 - 14
        chip(x0 + 6, cy, c["chip"], c["color"], size=8)
        src = c["src"]
        d.text((x1 - 5 - d.textlength(src, font=SANS(8)), cy + 2), src,
               font=SANS(8), fill=MUTED)

# ============================================================ WORLD MAP + DIGEST
# Map on the left, numbered digest on the right. No pin-key list: the
# pins carry the story numbers and the map title says so.
BOT_Y0 = 716
MAP_X, MAP_Y, MAP_W, MAP_H = MX, 732, 470, 172
d.text((MAP_X, BOT_Y0), "Where it happened — pins = story numbers · red = lead",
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
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=(150, 164, 122))

# pins: (card number, lon, lat, label dx, label dy) — the dot sits on the
# true place, the numbered circle is fanned clear of the cluster.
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

# digest panel, right of the map: numbered lines 14–30, two columns,
# a source tag on every line.
DG_X, DG_Y, DG_W = MAP_X + MAP_W + 12, BOT_Y0, W - MX - (MAP_X + MAP_W + 12)
d.rectangle([DG_X, DG_Y, DG_X + DG_W, MAP_Y + MAP_H], fill=NAVY)
d.text((DG_X + 12, DG_Y + 8), "Also on Saturday 5 December", font=SANS_B(12),
       fill=GOLD)
DIGEST = [
    (14, "Odisha hooch toll 33; 65 held.", "Sambad"),
    (15, "Mangione seeks max 25 years.", "CNN"),
    (16, "Guterres: keep Hormuz open.", "Al Jazeera"),
    (17, "Brentford 1–1 Man City, 88′.", "Reuters"),
    (18, "Hegseth hails execution.", "USA Today"),
    (19, "Houthis threaten Aramco HQ.", "IANS"),
    (20, "Australia heatwave, day two.", "Reuters"),
    (21, "Army filmed the execution.", "USA Today"),
    (22, "F1: Red Bull & McLaren tied 456.", "Autosport"),
    (23, "Hanukkah: 2nd candle lit Sat.", "Calendar"),
    (24, "India rejects Reko Diq claim.", "IBNS"),
    (25, "SpiceJet grounds flights 5–10 Dec.", "NE Herald"),
    (26, "Narang elected IOA president.", "Indoreads"),
    (27, "Japan scrambles jets, Senkakus.", "Japan Times"),
    (28, "Pope hosts Concert with Poor.", "Vatican News"),
    (29, "Gambia counts; result Sunday.", "AP"),
    (30, "MI6 warns of AI “cognitive warfare”.", "CNN"),
]
col_w = (DG_W - 24) / 2
for i, (num, txt, src) in enumerate(DIGEST):
    col = i // 9
    row = i % 9
    x = DG_X + 12 + col * col_w
    y = DG_Y + 30 + row * 16
    nf = SANS_B(9)
    d.text((x, y), str(num), font=nf, fill=GOLD)
    tx = x + d.textlength(str(num), font=nf) + 5
    tf = SANS(9)
    d.text((tx, y), txt, font=tf, fill=(255, 255, 255))
    sx = tx + d.textlength(txt, font=tf) + 4
    d.text((sx, y), src, font=SANS(8), fill=(170, 185, 205))

# ============================================================ DATE CHECK STRIP
DC_Y0, DC_Y1 = 912, 934
d.rectangle([MX, DC_Y0, W - MX, DC_Y1], fill=(250, 236, 232), outline=RED, width=1)
dc_head = "DATE CHECK  ·  NOT 5 DEC:  "
dc_items = ("Fujian fire 4 Dec · F-16 down 4 Dec · Sarov 3 Dec · "
            "Havana plane 4 Dec · Shiveluch 4 Dec · Nepal 3 Dec · "
            "Bolton 4 Dec · Kim–Xi 3 Dec · Choi verdicts 4 Dec · "
            "Chess G9 4 Dec · Georgia–Texas Sun 00:43 UTC")
d.text((MX + 8, DC_Y0 + 6), dc_head, font=SANS_B(8.5), fill=RED)
d.text((MX + 8 + d.textlength(dc_head, font=SANS_B(8.5)), DC_Y0 + 6),
       dc_items, font=SANS(8), fill=INK)

# ============================================================ FOOTER
rule_h(MX, W - MX, 944, fill=INK, width=2)
fy = 950
lx = MX
for label, col in [("CONFIRMED", CHIP_CONFIRMED), ("OFFICIAL", CHIP_OFFICIAL),
                   ("REPORTED", CHIP_REPORTED), ("CLAIM", CHIP_CLAIM)]:
    d.rectangle([lx, fy + 1, lx + 9, fy + 10], fill=col)
    lx += 13
    d.text((lx, fy), label, font=SANS_B(8.5), fill=INK)
    lx += d.textlength(label, font=SANS_B(8.5)) + 5
    expl = {"CONFIRMED": "2+ outlets", "OFFICIAL": "gov't / army",
            "REPORTED": "one outlet", "CLAIM": "unverified"}[label]
    d.text((lx, fy), expl, font=SANS(8.5), fill=MUTED)
    lx += d.textlength(expl, font=SANS(8.5)) + 16
note = "A record, not a forecast — compiled 6 Dec from reports dated 5 Dec."
d.text((W - MX - d.textlength(note, font=SANS(8.5)), fy), note,
       font=SANS(8.5), fill=MUTED)
fy = 966
srcs = "Sources: Reuters · AP · BBC · QNA · IAEA · Formula1.com · Vatican News · Japan Times · more inside"
d.text((MX, fy), srcs, font=SANS(8.5), fill=MUTED)
d.text((W - MX - d.textlength("THE SATURDAY WORLD", font=SANS_B(8.5)), fy),
       "THE SATURDAY WORLD", font=SANS_B(8.5), fill=MUTED)

img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")

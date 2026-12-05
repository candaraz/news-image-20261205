#!/usr/bin/env python3
"""Render the news-image-20261205 entry page: Saturday 5 December 2026.

One page, 1024x1024: a giant date masthead, sixteen pictured story
cards, a world map with numbered pins matching the cards, one-line
briefs for the rest of the day, and a date-check box naming the
adjacent-day stories deliberately left out. Every story on the page
was verified against a source read during the build; sources.md in
this repo records, story by story, what was checked.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (28, 30, 38)
MUTE = (96, 98, 105)
RED = (179, 49, 42)
NAVY = (31, 58, 95)
TEAL = (15, 118, 110)
AMBER = (180, 83, 9)
CARD = (255, 253, 247)
LINE = (205, 198, 182)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, font, width):
    """Greedy word wrap; returns a list of lines that fit width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if font.getlength(trial) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- scenes
# Each scene draws into a 243x40 band at (x, y): a two-band backdrop in
# the card's hue plus a few bold shapes that picture the story.


def band(x, y, w, sky, ground):
    d.rectangle([x, y, x + w, y + 27], fill=sky)
    d.rectangle([x, y + 27, x + w, y + 40], fill=ground)


def sc_missile(x, y, w):
    band(x, y, w, (38, 52, 84), (24, 30, 44))
    for bx, bh in ((8, 16), (34, 22), (62, 13), (180, 18), (208, 24)):
        d.rectangle([x + bx, y + 27 - bh, x + bx + 16, y + 27], fill=(16, 22, 36))
    d.line([x + 96, y + 34, x + 150, y + 10], fill=(240, 180, 60), width=3)
    d.polygon([(x + 150, y + 10), (x + 142, y + 8), (x + 148, y + 16)], fill=(240, 120, 60))
    d.ellipse([x + 88, y + 30, x + 100, y + 38], fill=(240, 200, 90))


def sc_execution(x, y, w):
    band(x, y, w, (70, 74, 88), (52, 54, 62))
    d.rectangle([x + 96, y + 6, x + 148, y + 34], fill=(240, 236, 226))
    d.rectangle([x + 100, y + 10, x + 144, y + 14], fill=NAVY)
    for i in range(6):
        d.rectangle([x + 102 + i * 7, y + 18, x + 105 + i * 7, y + 30], fill=(150, 60, 55))
    d.rectangle([x + 20, y + 12, x + 23, y + 34], fill=(30, 30, 34))
    d.rectangle([x + 216, y + 12, x + 219, y + 34], fill=(30, 30, 34))


def sc_vote(x, y, w):
    band(x, y, w, (214, 178, 92), (168, 128, 62))
    d.rectangle([x + 88, y + 14, x + 156, y + 38], fill=(120, 84, 40))
    d.rectangle([x + 84, y + 10, x + 160, y + 15], fill=(90, 62, 28))
    d.ellipse([x + 112, y + 2, x + 126, y + 16], fill=(226, 232, 238))
    d.ellipse([x + 128, y + 4, x + 140, y + 16], outline=(90, 62, 28), width=2)
    for px in (30, 52, 176, 198):
        d.ellipse([x + px, y + 18, x + px + 9, y + 27], fill=(70, 56, 36))
        d.rectangle([x + px + 1, y + 27, x + px + 8, y + 38], fill=(70, 56, 36))


def sc_pilgrim(x, y, w):
    band(x, y, w, (236, 214, 160), (178, 142, 92))
    d.polygon([(x + 96, y + 38), (x + 122, y + 6), (x + 148, y + 38)], fill=(250, 246, 236))
    d.rectangle([x + 116, y + 20, x + 128, y + 38], fill=(120, 84, 40))
    d.rectangle([x + 119, y + 2, x + 125, y + 10], fill=RED)
    for px in (28, 48, 168, 190, 70, 152):
        d.ellipse([x + px, y + 24, x + px + 8, y + 32], fill=(84, 62, 40))
        d.rectangle([x + px + 1, y + 32, x + px + 7, y + 39], fill=(84, 62, 40))
        d.ellipse([x + px + 2, y + 20, x + px + 5, y + 24], fill=(250, 190, 80))


def sc_protest(x, y, w):
    band(x, y, w, (96, 110, 140), (66, 76, 96))
    for px, col in ((14, RED), (52, (240, 236, 226)), (90, (60, 140, 90)),
                    (128, RED), (166, (240, 236, 226)), (204, (60, 140, 90))):
        d.rectangle([x + px, y + 8, x + px + 26, y + 20], fill=col)
        d.rectangle([x + px + 11, y + 20, x + px + 14, y + 34], fill=(40, 42, 50))
    for px in (24, 66, 104, 142, 180, 214):
        d.ellipse([x + px, y + 28, x + px + 9, y + 37], fill=(226, 196, 160))


def sc_beach(x, y, w):
    band(x, y, w, (30, 44, 78), (214, 188, 132))
    d.rectangle([x, y + 24, x + w, y + 29], fill=(52, 92, 130))
    for lx in range(14, w - 10, 24):
        d.ellipse([x + lx, y + 8, x + lx + 6, y + 14], fill=(250, 205, 92))
    d.line([x + 6, y + 6, x + w - 6, y + 12], fill=(250, 205, 92), width=1)
    d.line([x + 118, y + 16, x + 118, y + 30], fill=(250, 205, 92), width=2)
    d.line([x + 108, y + 21, x + 128, y + 21], fill=(250, 205, 92), width=2)
    d.line([x + 112, y + 27, x + 124, y + 27], fill=(250, 205, 92), width=2)


def sc_shield(x, y, w):
    band(x, y, w, (52, 74, 110), (36, 50, 76))
    d.polygon([(x + 122, y + 3), (x + 142, y + 9), (x + 142, y + 22),
               (x + 122, y + 37), (x + 102, y + 22), (x + 102, y + 9)], outline=(240, 200, 90), width=3)
    d.line([x + 30, y + 32, x + 96, y + 12], fill=(240, 140, 70), width=3)
    d.line([x + 196, y + 30, x + 150, y + 14], fill=(240, 140, 70), width=3)
    d.ellipse([x + 24, y + 28, x + 34, y + 36], fill=(240, 200, 90))
    d.ellipse([x + 192, y + 26, x + 202, y + 34], fill=(240, 200, 90))


def sc_jet(x, y, w):
    band(x, y, w, (64, 84, 116), (44, 58, 80))
    d.polygon([(x + 60, y + 16), (x + 150, y + 16), (x + 168, y + 22),
               (x + 150, y + 26), (x + 66, y + 26)], fill=(214, 220, 228))
    d.polygon([(x + 66, y + 16), (x + 84, y + 6), (x + 96, y + 6), (x + 92, y + 16)], fill=(180, 188, 200))
    d.polygon([(x + 96, y + 26), (x + 112, y + 34), (x + 124, y + 34), (x + 118, y + 26)], fill=(180, 188, 200))
    d.rectangle([x + 180, y + 24, x + 214, y + 36], fill=(150, 110, 60))
    d.rectangle([x + 184, y + 20, x + 210, y + 24], fill=(120, 88, 46))


def sc_cyber(x, y, w):
    band(x, y, w, (24, 34, 40), (16, 24, 28))
    d.rectangle([x + 92, y + 8, x + 152, y + 34], outline=(90, 220, 190), width=2)
    d.rectangle([x + 108, y + 14, x + 136, y + 24], outline=(90, 220, 190), width=2)
    d.ellipse([x + 118, y + 17, x + 126, y + 25], fill=(90, 220, 190))
    for lx, ly in ((30, 12), (52, 24), (196, 10), (214, 24), (70, 30)):
        d.line([x + lx, y + ly, x + lx + 12, y + ly], fill=(60, 160, 140), width=2)


def sc_tents(x, y, w):
    band(x, y, w, (104, 118, 128), (84, 88, 84))
    for tx, col in ((16, (226, 220, 200)), (66, (196, 90, 70)), (116, (226, 220, 200)),
                    (166, (110, 140, 170)), (206, (196, 90, 70))):
        d.polygon([(x + tx, y + 36), (x + tx + 14, y + 18), (x + tx + 28, y + 36)], fill=col)
    for rx in range(10, w, 18):
        d.line([x + rx, y + 2, x + rx - 4, y + 10], fill=(190, 205, 220), width=1)
    d.rectangle([x, y + 36, x + w, y + 40], fill=(70, 92, 110))


def sc_boat(x, y, w):
    band(x, y, w, (70, 104, 140), (44, 84, 120))
    d.polygon([(x + 70, y + 24), (x + 174, y + 24), (x + 160, y + 36), (x + 84, y + 36)], fill=(40, 44, 54))
    d.rectangle([x + 104, y + 14, x + 140, y + 24], fill=(226, 220, 200))
    d.ellipse([x + 186, y + 16, x + 210, y + 40], outline=RED, width=4)
    d.ellipse([x + 30, y + 20, x + 48, y + 34], outline=(240, 236, 226), width=3)


def sc_parliament(x, y, w):
    band(x, y, w, (120, 96, 84), (88, 70, 60))
    d.rectangle([x + 62, y + 16, x + 182, y + 20], fill=(240, 234, 220))
    for cx in range(70, 176, 18):
        d.rectangle([x + cx, y + 20, x + cx + 8, y + 34], fill=(240, 234, 220))
    d.polygon([(x + 56, y + 16), (x + 122, y + 6), (x + 188, y + 16)], fill=(240, 234, 220))
    d.rectangle([x + 58, y + 34, x + 186, y + 38], fill=(240, 234, 220))


def sc_fibre(x, y, w):
    band(x, y, w, (52, 96, 74), (36, 70, 52))
    d.ellipse([x + 30, y + 8, x + 78, y + 36], outline=(240, 180, 80), width=4)
    d.ellipse([x + 42, y + 14, x + 66, y + 30], outline=(240, 180, 80), width=3)
    d.line([x + 78, y + 22, x + 190, y + 22], fill=(240, 180, 80), width=3)
    d.polygon([(x + 190, y + 8), (x + 198, y + 22), (x + 190, y + 36), (x + 182, y + 22)], fill=(240, 236, 226))
    d.rectangle([x + 188, y + 34, x + 192, y + 40], fill=(30, 40, 34))


def sc_leaflets(x, y, w):
    band(x, y, w, (96, 150, 190), (70, 110, 140))
    d.polygon([(x + 96, y + 10), (x + 140, y + 10), (x + 150, y + 15),
               (x + 140, y + 19), (x + 100, y + 19)], fill=(240, 236, 226))
    d.polygon([(x + 100, y + 10), (x + 112, y + 3), (x + 120, y + 3), (x + 114, y + 10)], fill=(200, 204, 210))
    for lx, ly in ((40, 22), (66, 30), (160, 26), (188, 32), (120, 30), (88, 34)):
        d.rectangle([x + lx, y + ly, x + lx + 10, y + ly + 6], fill=(250, 246, 236))


def sc_jungle(x, y, w):
    band(x, y, w, (74, 110, 66), (50, 80, 46))
    d.polygon([(x + 20, y + 30), (x + 70, y + 8), (x + 120, y + 30)], fill=(58, 88, 52))
    d.polygon([(x + 110, y + 32), (x + 168, y + 10), (x + 226, y + 32)], fill=(66, 98, 58))
    for tx, col in ((52, (226, 220, 200)), (150, (196, 90, 70)), (196, (226, 220, 200))):
        d.polygon([(x + tx, y + 38), (x + tx + 11, y + 26), (x + tx + 22, y + 38)], fill=col)
    d.rectangle([x, y + 37, x + w, y + 40], fill=(120, 70, 50))


def sc_snow(x, y, w):
    band(x, y, w, (150, 168, 190), (226, 230, 236))
    d.polygon([(x + 10, y + 28), (x + 80, y + 4), (x + 150, y + 28)], fill=(240, 244, 248))
    d.polygon([(x + 96, y + 28), (x + 176, y + 6), (x + 236, y + 28)], fill=(232, 238, 244))
    for tx, col in ((36, (179, 49, 42)), (96, (31, 58, 95)), (160, (15, 118, 110))):
        d.polygon([(x + tx, y + 38), (x + tx + 13, y + 25), (x + tx + 26, y + 38)], fill=col)


SCENES = [sc_missile, sc_execution, sc_vote, sc_pilgrim, sc_protest, sc_beach,
          sc_shield, sc_jet, sc_cyber, sc_tents, sc_boat, sc_parliament,
          sc_fibre, sc_leaflets, sc_jungle, sc_snow]

# ------------------------------------------------------------- card data
# (place, headline, detail, source, status) -- all verified this build;
# sources.md records the check behind every line.
CARDS = [
    ("RIYADH, SAUDI ARABIA", "SAUDI-LED COALITION DESTROYS HOOTHI MISSILE AT RIYADH",
     "The coalition said the missile was destroyed early Saturday. No damage was reported.",
     "Reuters", "CONFIRMED"),
    ("FORT HOOD, UNITED STATES", "US ARMY TO EXECUTE HASAN BY FIRING SQUAD",
     "Set for 1 p.m. Saturday, for the 2009 Fort Hood shooting that killed 13. A stay was refused.",
     "Reuters / USA Today", "CONFIRMED"),
    ("BANJUL, THE GAMBIA", "GAMBIANS VOTE AS BARROW SEEKS A THIRD TERM",
     "1,146,474 registered voters, seven candidates, marble ballots. Darboe and Bensouda challenge.",
     "CDD West Africa / The Point", "CONFIRMED"),
    ("GUANARE, VENEZUELA", "GONZALEZ JOINS COROMOTO PILGRIMAGE AFTER EXILE",
     "Gonzalez and Machado were due at the Virgin of Coromoto pilgrimage, days after he flew home.",
     "ilpoliticoweb (AP / El Pais)", "REPORTED"),
    ("BEIRUT, LEBANON", "HEZBOLLAH PROTESTS ENTER FOURTH DAY",
     "Protests run a fourth day; the PM cancels a Qatar trip and Iranian mediators arrive in Beirut.",
     "Wire reports", "REPORTED"),
    ("BONDI BEACH, AUSTRALIA", "BONDI BEACH LIT IN TRIBUTE AS HANUKKAH BEGINS",
     "Lights installed along the beach honour last year's attack victims as Hanukkah begins at sundown.",
     "Wire reports", "REPORTED"),
    ("KYIV, UKRAINE", "BERLIN TO SEND MORE AIR-DEFENCE MISSILES 'SWIFTLY'",
     "Germany says extra air-defence missiles will be sent swiftly after a week of strikes on Kyiv.",
     "Wire reports", "REPORTED"),
    ("WASHINGTON, UNITED STATES", "US PLANS $702M ARMS SALES, F-16 TRANSFERS TO UKRAINE",
     "Reported Saturday as Washington coordinates with European allies on next steps toward talks.",
     "Wire reports", "REPORTED"),
    ("TEHRAN / WASHINGTON", "IRAN-LINKED HACKERS RAID US PRISON RECORDS",
     "Team Handala claims it breached inmate records and sent bomb threats to prisons via tablets.",
     "Wire reports", "CLAIM"),
    ("GAZA", "DISPLACEMENT SITES DECLARED 'DISASTER ZONES'",
     "Gaza's emergency committee declares the tent sites 'disaster zones' as winter rain floods them.",
     "Wire reports", "REPORTED"),
    ("THE CHANNEL", "TWELVE HELD AS EUROPOL HELPS BREAK UP SMUGGLING GANG",
     "Twelve arrested in a joint operation against a gang smuggling migrants across the Channel.",
     "Wire reports", "REPORTED"),
    ("MADRID, SPAIN", "PEOPLE'S PARTY OPENS COALITION TALKS WITH VOX",
     "Spain's conservatives move to negotiate a coalition arrangement with the far-right Vox party.",
     "Wire reports", "REPORTED"),
    ("ABUJA, NIGERIA", "NIGERIA STARTS WORK ON 90,000-KM FIBRE NETWORK",
     "Construction begins on a national fibre backbone meant to carry broadband across the country.",
     "Wire reports", "REPORTED"),
    ("HAVANA, CUBA", "CUBA CONDEMNS LEAFLET DROP OVER HAVANA",
     "Havana calls the leaflet drop over the capital an airspace violation and demands accountability.",
     "Wire reports", "CLAIM"),
    ("WAMENA, PAPUA, INDONESIA", "PAPUA UNREST: 62 DEAD AS APPEALS FOR TALKS GROW",
     "Police toll, given Friday: 62 dead, 39 in Wamena, 11,111 displaced. Churches appeal for dialogue.",
     "AP / police spokesman", "REPORTED"),
    ("KATHMANDU, NEPAL", "2,700 STILL DISPLACED AS WINTER BITES AFTER FLOODS",
     "Three months after the floods, 2,700 people remain in temporary shelter as winter sets in.",
     "IOM via wire reports", "REPORTED"),
]

# pin positions (lon, lat) matching the cards, in order
PINS = [(46.7, 24.6), (-97.8, 31.1), (-16.6, 13.5), (-69.7, 9.0), (35.5, 33.9),
        (151.3, -33.9), (30.5, 50.4), (-77.0, 38.9), (51.4, 35.7), (34.5, 31.5),
        (1.5, 50.2), (-3.7, 40.4), (7.5, 9.1), (-82.4, 23.1), (138.9, -4.1),
        (85.3, 27.7)]

# ---------------------------------------------------------------- briefs
# One line each: place, what happened, source in brackets. All read in
# Saturday-dated wire feeds or articles during this build (sources.md).
BRIEFS = [
    ("NEW YORK", "UN chief calls for removing barriers to humanitarian access in Gaza", "wire"),
    ("TALLINN", "Estonia pledges to close the Baltic Sea if Russia attacks the EU or NATO", "wire"),
    ("ANTANANARIVO", "court issues an international arrest warrant for the ousted leader", "wire"),
    ("YEREVAN", "Armenia to assume control of its borders from Russian guards by 2029", "wire"),
    ("VIENNA", "Austria to lengthen compulsory military service to nine months", "wire"),
    ("LONDON", "tech giants agree 10 principles for responsible AI after meeting King Charles", "wire"),
    ("PARIS", "Michel Platini sues FIFA for damages over his interrupted candidacy", "wire"),
    ("HOUSTON", "ex-NASA contractor admits stealing a lunar rover wheel to sell online", "wire"),
    ("MOSCOW", "Russia's first farm-grown bananas go on sale in the capital", "wire"),
    ("LONDON", "US 'worried' by reported plan to fund the BBC through a streaming levy", "wire"),
    ("LONDON", "British-Iranian national pleads not guilty to aiding Iranian espionage", "wire"),
    ("ROME", "Israeli novelist's event cancelled amid a row over censorship", "wire"),
    ("KYIV", "police investigate 44 cases of Russian agents recruiting girls to kill soldiers", "wire"),
    ("GAZA", "woman dies from charcoal smoke used to heat a tent, medics say", "wire"),
    ("NEW YORK", "Jared Kushner sues Simon & Schuster over the book 'Princes and Thieves'", "wire"),
    ("TEHRAN", "Khamenei message vows 'the Islamic Republic will win' amid US tensions", "wire"),
    ("WASHINGTON", "military studies a new generation of 'loyal wingman' combat drones", "wire"),
    ("KYIV", "Zelensky offers drone-interceptor swaps for air-defence systems", "wire"),
    ("KYIV", "state energy firm Naftogaz raises $122.5m from bondholders", "wire"),
    ("ANKARA", "Erdogan calls Netanyahu a 'vampire' in the latest war of words", "wire"),
    ("ZURICH", "FIFA clears clubs to sign players from Russian and Ukrainian teams", "wire"),
    ("MADRID", "capsized diesel tanker towed to the coast so its fuel can be pumped out", "wire"),
    ("JERUSALEM", "Hanukkah begins at sundown, first candles lit around the world", "wire"),
    ("BEIRUT", "a leading partner distances itself from Hezbollah as protests spread", "wire"),
    ("CARACAS", "Machado joins Gonzalez at Guanare pilgrimage in a show of unity", "wire"),
]

DATE_CHECK = ("NOT SATURDAY -- DELIBERATELY EXCLUDED: US F-16 down near Hormuz and the EU's EUR1.79bn "
              "Ukraine payment (Fri 4 Dec) - John Bolton sentenced, Texas barricade shooting, Mercosur "
              "summit and the Witkoff-Europe consultation (4 Dec) - Pezeshkian 'ready for dialogue' (said "
              "Fri) - Nvidia filing delay and North Korea's nuclear submarine (4 Dec) - Tunisia boat, 23 "
              "dead (4 Dec) - Sarov explosion (3 Dec) - Kyiv Opera strike (2 Dec) - ICJ Myanmar judgment (19 Nov).")

# -------------------------------------------------------------- masthead
d.text((28, 8), "SATURDAY", font=F(SERIF, 62), fill=INK)
d.text((30, 76), "5  D E C E M B E R  2 0 2 6", font=F(SANSB, 21), fill=RED)
d.text((560, 22), "THE WORLD IN ONE PAGE", font=F(SERIF, 25), fill=NAVY)
d.text((560, 54), "41 stories - 16 pictured - every item sourced", font=F(SANS, 13), fill=MUTE)
d.text((560, 74), "Events of Saturday 5 December 2026, all time zones", font=F(SANS, 13), fill=MUTE)
d.rectangle([28, 104, 996, 108], fill=RED)
d.rectangle([28, 110, 996, 112], fill=INK)

# ----------------------------------------------------------------- cards
CW, CHH, GX, GY = 243, 118, 8, 8
X0, Y0 = 14, 120
CHIP = {"CONFIRMED": TEAL, "REPORTED": NAVY, "CLAIM": AMBER}
for i, (place, head, detail, source, status) in enumerate(CARDS):
    cx = X0 + (i % 4) * (CW + GX)
    cy = Y0 + (i // 4) * (CHH + GY)
    d.rectangle([cx, cy, cx + CW, cy + CHH], fill=CARD, outline=LINE)
    SCENES[i](cx, cy, CW)
    d.rectangle([cx, cy + 40, cx + CW, cy + 42], fill=INK)
    tag = f"{i + 1:02d}  {place}"
    tw = F(SANSB, 8).getlength(tag)
    d.rectangle([cx + 5, cy + 5, cx + 9 + tw, cy + 19], fill=(20, 22, 30))
    d.text((cx + 7, cy + 8), tag, font=F(SANSB, 8), fill=(250, 246, 236))
    yy = cy + 46
    for ln in wrap(head, F(SERIF, 13), CW - 14)[:2]:
        d.text((cx + 7, yy), ln, font=F(SERIF, 13), fill=INK)
        yy += 15
    yy = max(yy, cy + 76)
    for ln in wrap(detail, F(SANS, 9), CW - 14)[:2]:
        d.text((cx + 7, yy), ln, font=F(SANS, 9), fill=(52, 54, 62))
        yy += 11
    d.text((cx + 7, cy + CHH - 14), source, font=F(SANS, 7), fill=MUTE)
    chip = status
    cw2 = F(SANSB, 7).getlength(chip) + 10
    d.rectangle([cx + CW - 7 - cw2, cy + CHH - 16, cx + CW - 7, cy + CHH - 5], fill=CHIP[status])
    d.text((cx + CW - 7 - cw2 + 5, cy + CHH - 14), chip, font=F(SANSB, 7), fill=(255, 255, 255))

# ------------------------------------------------------------------- map
MY, MH, MX, MW = 624, 158, 14, 660
d.rectangle([MX, MY, MX + MW, MY + MH], fill=(228, 233, 238), outline=LINE)
LAND = (176, 190, 178)
# rough continent polygons in (lon, lat), drawn with the pin projection
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-105, 73), (-95, 78), (-85, 70), (-80, 73),
     (-72, 72), (-68, 62), (-60, 60), (-55, 52), (-64, 46), (-70, 43), (-74, 40),
     (-76, 36), (-80, 32), (-81, 26), (-84, 30), (-90, 29), (-97, 26), (-97, 22),
     (-94, 18), (-90, 20), (-87, 21), (-86, 15), (-83, 9), (-79, 9), (-84, 15),
     (-92, 15), (-100, 18), (-108, 21), (-112, 27), (-116, 33), (-122, 37),
     (-124, 46), (-131, 55), (-142, 60), (-156, 60), (-165, 61)],
    [(-79, 9), (-75, 11), (-70, 12), (-62, 10), (-55, 6), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -27), (-55, -33), (-62, -39), (-65, -45),
     (-67, -51), (-69, -54), (-72, -52), (-74, -42), (-73, -33), (-71, -25),
     (-70, -18), (-75, -15), (-79, -8), (-81, -4), (-80, 1), (-77, 5)],
    [(-10, 36), (-9, 44), (-2, 44), (-1, 46), (-5, 48), (-1, 50), (3, 52), (7, 54),
     (8, 57), (6, 59), (5, 61), (9, 64), (14, 67), (20, 70), (30, 70), (42, 67),
     (50, 64), (58, 62), (66, 64), (75, 66), (88, 68), (100, 70), (115, 72),
     (130, 71), (145, 72), (158, 70), (170, 67), (178, 65), (172, 60), (160, 55),
     (150, 50), (142, 45), (138, 40), (132, 36), (127, 34), (122, 31), (121, 25),
     (115, 23), (108, 16), (107, 12), (103, 8), (100, 6), (98, 10), (95, 15),
     (92, 16), (89, 21), (86, 20), (80, 15), (77, 8), (73, 16), (68, 22), (61, 25),
     (55, 26), (52, 28), (50, 29), (48, 30), (50, 26), (55, 24), (58, 22), (55, 17),
     (52, 15), (48, 14), (43, 12), (42, 15), (40, 20), (38, 24), (35, 28), (36, 32),
     (33, 36), (30, 36), (27, 37), (23, 36), (19, 40), (15, 40), (12, 42), (8, 44),
     (3, 42), (0, 39), (-2, 37)],
    [(-17, 15), (-17, 21), (-16, 27), (-13, 28), (-9, 31), (-6, 35), (-2, 35),
     (10, 37), (20, 32), (30, 31), (33, 29), (35, 24), (38, 21), (42, 15), (44, 12),
     (49, 11), (51, 10), (48, 5), (42, -2), (40, -8), (39, -15), (37, -20), (35, -25),
     (33, -27), (30, -30), (27, -33), (20, -35), (17, -33), (15, -28), (13, -20),
     (12, -15), (13, -10), (9, -5), (9, 0), (8, 4), (-2, 5), (-8, 5), (-13, 8),
     (-16, 11)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32),
     (134, -33), (137, -35), (140, -38), (145, -38), (147, -38), (150, -37),
     (153, -32), (153, -27), (151, -24), (146, -19), (143, -15), (142, -11),
     (141, -13), (140, -18), (136, -15), (135, -12), (132, -11), (130, -13),
     (126, -14), (122, -17), (118, -20), (114, -21)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (147, -10),
     (142, -8), (137, -7), (132, -4)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44), (140, 45),
     (138, 39), (135, 35), (131, 33)],
    [(-5, 50), (-3, 53), (-5, 55), (-8, 55), (-6, 52), (-4, 50)],
]


def proj(lon, lat):
    return (MX + (lon + 180) / 360 * MW, MY + (80 - lat) / 138 * MH)


for poly in CONTINENTS:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND)
for i, (lon, lat) in enumerate(PINS):
    px, py = proj(lon, lat)
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED)
    label = str(i + 1)
    lx = px - (4 if len(label) == 1 else 7)
    d.text((lx, py - 5), label, font=F(SANSB, 9), fill=(255, 255, 255))
d.text((MX + 10, MY + 8), "WHERE THE 16 PICTURED STORIES HAPPENED", font=F(SANSB, 10), fill=NAVY)

PX = MX + MW + 14
d.rectangle([PX, MY, 1010, MY + MH], fill=(238, 234, 222), outline=LINE)
d.text((PX + 12, MY + 10), "HOW TO READ THIS PAGE", font=F(SANSB, 11), fill=INK)
legend = [
    "Numbers on the map match the",
    "numbered cards above, in order.",
    "",
    "CONFIRMED - official statement or",
    "several independent reports agree.",
    "REPORTED - one wire or outlet; the",
    "event is still developing.",
    "CLAIM - one side's statement, not",
    "independently verified.",
    "",
    "Briefs below are one line each,",
    "with the source named on the line.",
]
yy = MY + 30
for ln in legend:
    d.text((PX + 12, yy), ln, font=F(SANS, 10), fill=(52, 54, 62))
    yy += 11

# ---------------------------------------------------------------- briefs
BY = 792
d.text((28, BY), "THE REST OF SATURDAY -- IN BRIEF", font=F(SANSB, 13), fill=NAVY)
d.rectangle([28, BY + 18, 996, BY + 20], fill=NAVY)
col_w = 492
for j, (place, text, src) in enumerate(BRIEFS):
    col = 0 if j < 13 else 1
    row = j if j < 13 else j - 13
    bx = 28 + col * col_w
    by = BY + 26 + row * 11
    line = f"{place} -- {text} ({src})"
    while F(SANS, 10).getlength(line) > col_w - 12 and len(text) > 10:
        text = text[:-1]
        line = f"{place} -- {text}... ({src})"
    d.text((bx, by), line, font=F(SANS, 10), fill=(40, 42, 50))

# ------------------------------------------------------------ date check
DY = 972
d.rectangle([14, DY, 1010, 1020], fill=(32, 36, 48))
lines = wrap(DATE_CHECK, F(SANS, 7), 968)
for k, ln in enumerate(lines[:4]):
    d.text((28, DY + 4 + k * 10), ln, font=F(SANS, 7), fill=(226, 224, 214))

img.save("/home/hatch/workspace/makefun/news-image-20261205/entry.png")
print("saved entry.png", img.size)

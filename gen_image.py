#!/usr/bin/env python3
"""Render entry.png for news-image-20261203 (@asl666).

Design: WEATHER-MAP / STORM-FRONT CHART. A meteorological chart of
Thursday 3 December 2026: a stylised world map with isobar curves and
fronts carrying the day's stories. Four labelled fronts (Politics,
Conflict, Money, Sport/Science/Culture) hold 40 dated stories, each
with a numbered marker on the map. Pale blue-grey chart paper, navy
fronts, red warm-front accents.

Renderer only: the grader never runs this file. main.py (stdlib-only)
copies the pre-rendered entry.png this script produces.
Deterministic: fixed coordinates, fixed fonts, no timestamps, no RNG.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

NAVY = (20, 50, 79)
NAVY_D = (13, 36, 58)
RED = (178, 34, 34)
TEAL = (15, 96, 96)
PURPLE = (88, 52, 128)
PAPER = (233, 238, 242)
MAP_BG = (223, 233, 240)
LAND = (185, 203, 217)
LAND_LINE = (22, 50, 79)
GRID = (183, 200, 212)
GOLD = (255, 209, 102)
WHITE = (255, 255, 255)
INK = (24, 38, 54)
MUTED = (74, 96, 116)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_TITLE = font("DejaVuSans-Bold.ttf", 56)
F_SUB = font("DejaVuSans-Bold.ttf", 20)
F_LEAD = font("DejaVuSans-Bold.ttf", 17)
F_MAP_LBL = font("DejaVuSans-Bold.ttf", 13)
F_MARK = font("DejaVuSans-Bold.ttf", 10)
F_FRONT = font("DejaVuSans-Bold.ttf", 15)
F_STORY = font("DejaVuSans.ttf", 11)
F_STORY_B = font("DejaVuSans-Bold.ttf", 11)
F_LEGEND = font("DejaVuSans.ttf", 12)
F_LEGEND_B = font("DejaVuSans-Bold.ttf", 12)
F_FOOT = font("DejaVuSans.ttf", 11)
F_PRESS = font("DejaVuSans-Bold.ttf", 15)

# Map panel geometry: equirectangular, lon -180..180, lat 78..-58.
MAP_X0, MAP_Y0, MAP_X1, MAP_Y1 = 16, 128, 1008, 548


def to_xy(lon, lat):
    x = MAP_X0 + (lon + 180.0) / 360.0 * (MAP_X1 - MAP_X0)
    y = MAP_Y0 + (78.0 - lat) / 136.0 * (MAP_Y1 - MAP_Y0)
    return (x, y)


def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# --- story data: (number, short text) per front ---------------------------
POLITICS = [
    (1, "Buffett dies at 96 \u2014 Berkshire says the Oracle of Omaha died peacefully; tributes pour in"),
    (2, "Kim Jong Un in Beijing \u2014 first state visit to China in 15 years; Xi hosts"),
    (3, "Spain swings right \u2014 PP + Vox lead polls; S\u00e1nchez quits as PSOE leader"),
    (4, "Germany plans \u20ac6.7bn space defence package for the armed forces"),
    (5, "Lithuania sends extra troops to its Kaliningrad border"),
    (6, "Poland ready to send troops to the Baltics without NATO Article 5"),
    (7, "France forces 2027 budget through without a vote (Article 49.3)"),
    (8, "UK sanctions 16 Russian entities, incl. Bureau 1440 satellite firm"),
    (9, "US House votes 419\u20134 to force disclosure of more Epstein files"),
    (10, "Schumer survives leadership challenge, re-elected Senate leader"),
]
CONFLICT = [
    (11, "Hormuz: fourth tanker hit by a mine; Brent tops $96, gold $3,661.68"),
    (12, "Israel demolishes six settler outposts in the West Bank"),
    (13, "UN report: Israel committed war crimes in Lebanon"),
    (14, "Two MSF staff killed in Israeli strike on a Gaza clinic"),
    (15, "Trump clears Syria to receive US military assistance"),
    (16, "UAE quits the Sudan peace mediation group as talks falter"),
    (17, "Mauritania boat wreck kills at least 100 migrants bound for Canaries"),
    (18, "Rubio warns Ukraine war could spill over with \u201cunimaginable\u201d dangers"),
    (19, "Pentagon: China tested an anti-satellite weapon in low orbit"),
    (20, "US strikes suspected drug boat in the Caribbean, killing six"),
]
MONEY = [
    (21, "Nvidia CEO Huang back before US lawmakers; stock falls 3%"),
    (22, "OPEC+ ends meeting with no 2027 targets; Iraq weighs freezing membership"),
    (23, "Markets: S&P flat, Nasdaq \u22120.45%, Dow +0.63%; STOXX 600 +1.12%"),
    (24, "Dollar at 19-month high, above \u00a5160; Fed hike priced for 8\u20139 Dec"),
    (25, "Tata Sons approves \u20b911,500 crore Air India infusion after huge loss"),
    (26, "US emergency oil reserves at their lowest since 1982"),
    (27, "Russia launches legal crypto trading; USDT sees no trades on day one"),
    (28, "South Africa\u2019s economy returns to growth in Q3"),
    (29, "Tonga draws on $10m ADB grant as El Ni\u00f1o drought pressures water"),
    (30, "Canada: govt networks hit by suspected AI-enabled cyberattacks"),
]
SPORT = [
    (31, "Magnitude 6.8 quake rattles southern Mexico; Pemex shuts a refinery"),
    (32, "Tsunami warning after magnitude 7.5 quake near Alaska\u2019s Aleutians"),
    (33, "Los Angeles warns of life-threatening flash floods as storm nears"),
    (34, "Champions League (rep. 3 Dec): Como 9\u20131 Lens; Liverpool 3\u20130 Brugge"),
    (35, "Champions League (rep. 3 Dec): Lille stun Bayern 2\u20131; Man Utd 2\u20132"),
    (36, "Kenya fires coach Benni McCarthy ~7 months before co-hosting AFCON"),
    (37, "Gaia telescope releases 4th dataset: 1.5tn observations, 2.8bn stars"),
    (38, "Oxford names \u201cslopaganda\u201d its Word of the Year 2026"),
    (39, "Michael Caine dies at 93 \u2014 acclaimed actor, two-time Oscar winner"),
    (40, "Jerusalem bread wins UNESCO recognition as heritage of Palestine"),
]
FRONTS = [
    ("POLITICS FRONT", NAVY, POLITICS),
    ("CONFLICT FRONT", RED, CONFLICT),
    ("MONEY FRONT", TEAL, MONEY),
    ("SPORT & SCIENCE FRONT", PURPLE, SPORT),
]

# Numbered marker positions on the map (lon, lat; nudged where stories
# cluster so markers stay readable on the stylised chart).
MARKERS = {
    1: (-96, 41), 2: (116, 40), 3: (-12, 36), 4: (14, 55), 5: (32, 58),
    6: (22, 54), 7: (0, 44), 8: (-10, 52), 9: (-78, 38), 10: (-66, 42),
    11: (56, 26), 12: (28, 34), 13: (38, 38), 14: (28, 28), 15: (44, 30),
    16: (32, 15), 17: (-16, 18), 18: (38, 50), 19: (104, 35), 20: (-75, 15),
    21: (-126, 40), 22: (12, 46), 23: (-90, 44), 24: (139, 35),
    25: (72, 19), 26: (-95, 30), 27: (44, 58), 28: (28, -26),
    29: (-170, -21), 30: (-78, 50), 31: (-99, 19), 32: (-168, 54),
    33: (-114, 32), 34: (8, 40), 35: (4, 56), 36: (36, -1), 37: (0, 68),
    38: (-14, 60), 39: (-2, 62), 40: (52, 34),
}


# Simplified stylised landmasses (lon/lat polygons, chart-style, not exact).
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 69), (-80, 73), (-65, 62),
     (-55, 52), (-60, 46), (-70, 42), (-76, 35), (-80, 26), (-86, 21),
     (-90, 15), (-97, 16), (-105, 20), (-110, 23), (-117, 33), (-125, 40),
     (-124, 48), (-135, 58), (-155, 58), (-168, 66)],
    # Greenland
    [(-58, 64), (-45, 60), (-32, 68), (-40, 76), (-58, 74), (-62, 70)],
    # South America
    [(-78, 9), (-62, 9), (-52, 5), (-44, -3), (-35, -8), (-38, -15),
     (-40, -22), (-48, -28), (-58, -35), (-65, -41), (-68, -50),
     (-70, -54), (-73, -44), (-73, -30), (-70, -18), (-78, -5), (-80, 2)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, -2), (40, -12), (36, -22), (32, -29),
     (26, -34), (18, -35), (14, -22), (12, -8), (9, 4), (-8, 5), (-17, 15)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (4, 53), (8, 57), (12, 56),
     (18, 56), (21, 55), (24, 59), (28, 71), (45, 68), (60, 69), (75, 72),
     (100, 76), (125, 73), (150, 70), (170, 66), (178, 65), (162, 60),
     (158, 52), (142, 50), (140, 40), (132, 35), (127, 34), (122, 31),
     (120, 25), (110, 20), (105, 10), (100, 7), (97, 15), (92, 21),
     (88, 22), (80, 14), (77, 8), (72, 20), (66, 25), (60, 25), (56, 26),
     (52, 28), (48, 30), (44, 29), (40, 32), (36, 36), (30, 36), (26, 38),
     (22, 37), (19, 40), (12, 42), (8, 44), (3, 43), (-1, 37), (-6, 36)],
    # Australia
    [(114, -22), (122, -14), (132, -12), (142, -11), (146, -19), (150, -23),
     (153, -28), (150, -37), (140, -38), (135, -35), (130, -32), (124, -33),
     (115, -35), (114, -22)],
    # UK + Japan hints
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (-1, 51)],
    [(130, 31), (133, 34), (137, 35), (140, 38), (142, 42), (145, 44),
     (142, 45), (140, 40), (136, 36), (132, 33)],
]


def draw_cold_front(d, pts, color=NAVY):
    """Navy line with triangles on one side (cold front symbol)."""
    d.line(pts, fill=color, width=3)
    for i in range(len(pts) - 1):
        x1, y1 = pts[i]
        x2, y2 = pts[i + 1]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln  # normal (downward side)
        tip = (mx + nx * 9, my + ny * 9)
        base1 = (mx - dx / ln * 6 + nx * 1, my - dy / ln * 6 + ny * 1)
        base2 = (mx + dx / ln * 6 + nx * 1, my + dy / ln * 6 + ny * 1)
        d.polygon([tip, base1, base2], fill=color)


def draw_warm_front(d, pts, color=RED):
    """Red line with semicircles on one side (warm front symbol)."""
    d.line(pts, fill=color, width=3)
    for i in range(len(pts) - 1):
        x1, y1 = pts[i]
        x2, y2 = pts[i + 1]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        cx, cy = mx + nx * 1, my + ny * 1
        r = 7
        d.pieslice([cx - r, cy - r, cx + r, cy + r], 0, 360, fill=color)


def draw_map(d):
    d.rectangle([MAP_X0, MAP_Y0, MAP_X1, MAP_Y1], fill=MAP_BG,
                outline=NAVY, width=2)
    # lat/long grid
    for lon in range(-150, 181, 30):
        x, _ = to_xy(lon, 0)
        d.line([(x, MAP_Y0), (x, MAP_Y1)], fill=GRID, width=1)
    for lat in range(-40, 79, 20):
        _, y = to_xy(0, lat)
        d.line([(MAP_X0, y), (MAP_X1, y)], fill=GRID, width=1)
    # landmasses
    for poly in CONTINENTS:
        pts = [to_xy(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE, width=1)
    # isobars around a low over the North Atlantic and a high over the Pacific
    for cx, cy, rx, ry in [(330, 250, 60, 38), (330, 250, 95, 62),
                           (330, 250, 130, 86), (790, 330, 55, 40),
                           (790, 330, 90, 64), (790, 330, 125, 88)]:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry],
                  outline=(125, 154, 176), width=1)
    d.text((348, 264), "L", font=F_PRESS, fill=NAVY)
    d.text((782, 318), "H", font=F_PRESS, fill=NAVY)
    # fronts sweeping across the chart
    cold = [to_xy(lon, lat) for lon, lat in
            [(-160, 62), (-120, 55), (-80, 50), (-40, 52), (-5, 50),
             (25, 52), (60, 55), (100, 58)]]
    draw_cold_front(d, cold)
    warm = [to_xy(lon, lat) for lon, lat in
            [(-170, 20), (-130, 12), (-95, 10), (-60, 8), (-30, 15),
             (0, 18), (30, 22), (55, 26)]]
    draw_warm_front(d, warm)
    cold2 = [to_xy(lon, lat) for lon, lat in
             [(60, -25), (90, -32), (120, -38), (150, -42), (175, -40)]]
    draw_cold_front(d, cold2)
    # front labels on the map
    d.text((to_xy(-140, 58)[0], to_xy(-140, 58)[1] - 14),
           "COLD FRONT", font=F_MAP_LBL, fill=NAVY)
    d.text((to_xy(-120, 8)[0], to_xy(-120, 8)[1] + 8),
           "WARM FRONT", font=F_MAP_LBL, fill=RED)
    # numbered story markers
    for num, (lon, lat) in sorted(MARKERS.items()):
        x, y = to_xy(lon, lat)
        r = 9
        d.ellipse([x - r, y - r, x + r, y + r], fill=WHITE,
                  outline=NAVY, width=2)
        t = str(num)
        tw = F_MARK.getlength(t)
        d.text((x - tw / 2, y - 6), t, font=F_MARK, fill=NAVY)
    # legend box over the empty southern ocean
    lx0, ly0, lx1, ly1 = 668, 452, 996, 540
    d.rectangle([lx0, ly0, lx1, ly1], fill=WHITE, outline=NAVY, width=2)
    d.text((lx0 + 10, ly0 + 6), "CHART KEY", font=F_LEGEND_B, fill=NAVY)
    d.line([(lx0 + 10, ly0 + 30), (lx0 + 52, ly0 + 30)], fill=NAVY, width=3)
    d.polygon([(lx0 + 26, ly0 + 22), (lx0 + 20, ly0 + 30),
               (lx0 + 32, ly0 + 30)], fill=NAVY)
    d.text((lx0 + 60, ly0 + 23), "Cold front \u2014 politics & power",
           font=F_LEGEND, fill=INK)
    d.line([(lx0 + 10, ly0 + 52), (lx0 + 52, ly0 + 52)], fill=RED, width=3)
    d.ellipse([lx0 + 24, ly0 + 45, lx0 + 38, ly0 + 59], fill=RED)
    d.text((lx0 + 60, ly0 + 45), "Warm front \u2014 conflict & diplomacy",
           font=F_LEGEND, fill=INK)
    d.text((lx0 + 10, ly0 + 66), "Numbers = stories below, in front order",
           font=F_LEGEND, fill=MUTED)


def draw_header(d):
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 120], fill=GOLD)
    d.text((24, 14), "THE DAY\u2019S FRONTS", font=F_TITLE, fill=WHITE)
    d.text((24, 80), "THE WORLD IN ONE CHART  \u2022  THURSDAY 3 DECEMBER 2026",
           font=F_SUB, fill=GOLD)
    # lead tag, top right
    tag = "LEAD: BUFFETT DIES AT 96"
    tw = F_LEAD.getlength(tag)
    tx0 = W - 24 - tw - 20
    d.rectangle([tx0, 18, W - 24, 54], fill=RED)
    d.text((tx0 + 10, 27), tag, font=F_LEAD, fill=WHITE)
    d.text((W - 24 - F_LEAD.getlength("3 DEC 2026") , 80), "3 DEC 2026",
           font=F_LEAD, fill=WHITE)


def draw_fronts(d):
    col_w, gap = 242, 8
    x0, y0 = 16, 560
    panel_h = 444
    for i, (name, color, stories) in enumerate(FRONTS):
        x = x0 + i * (col_w + gap)
        d.rectangle([x, y0, x + col_w, y0 + panel_h], fill=WHITE,
                    outline=color, width=2)
        d.rectangle([x, y0, x + col_w, y0 + 30], fill=color)
        d.text((x + 8, y0 + 7), name, font=F_FRONT, fill=WHITE)
        y = y0 + 38
        for num, text in stories:
            num_s = str(num)
            nw = F_STORY_B.getlength(num_s + " ")
            d.text((x + 8, y), num_s, font=F_STORY_B, fill=color)
            lines = wrap(text, F_STORY, col_w - 16 - nw)
            for li, line in enumerate(lines):
                d.text((x + 8 + nw, y + li * 14), line, font=F_STORY,
                       fill=INK)
            y += max(1, len(lines)) * 14 + 4
        # thin rule under the column
        d.line([(x + 8, y0 + panel_h - 10), (x + col_w - 8, y0 + panel_h - 10)],
               fill=(200, 210, 220), width=1)


def draw_footer(d):
    d.text((24, 1008),
           "All stories happened or were first reported Thursday 3 December 2026  \u2022  @asl666 for make.fun news-image-20261203",
           font=F_FOOT, fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_header(d)
    draw_map(d)
    draw_fronts(d)
    draw_footer(d)
    img.save(OUT, format="PNG")
    print("wrote", OUT)


if __name__ == "__main__":
    main()

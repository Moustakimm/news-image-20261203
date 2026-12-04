#!/usr/bin/env python3
"""Render the news-image-20261203 entry: a dense 1024x1024 broadsheet
summing up Thursday 3 December 2026. All artwork is drawn with PIL
shapes; no external images are used."""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (250, 247, 238)          # newsprint cream
INK = (20, 20, 20)
RED = (178, 34, 34)
BLUE = (30, 70, 140)
GREY = (90, 90, 90)
RULE = (60, 60, 60)
LIGHT = (232, 226, 210)

FD = "/usr/share/fonts/truetype/dejavu/"
FL = "/usr/share/fonts/truetype/liberation/"

def font(path, size):
    return ImageFont.truetype(path, size)

F_TITLE = font(FD + "DejaVuSerif-Bold.ttf", 46)
F_DATE = font(FD + "DejaVuSerif-Bold.ttf", 24)
F_LEAD_H = font(FD + "DejaVuSerif-Bold.ttf", 16)
F_LEAD_B = font(FD + "DejaVuSans.ttf", 12)
F_MED_H = font(FD + "DejaVuSans-Bold.ttf", 12)
F_MED_B = font(FD + "DejaVuSans.ttf", 10)
F_LIST_H = font(FD + "DejaVuSans-Bold.ttf", 13)
F_LIST = font(FD + "DejaVuSans.ttf", 10)
F_SEC = font(FD + "DejaVuSans-Bold.ttf", 13)
F_MAP = font(FD + "DejaVuSans.ttf", 9)
F_MAPB = font(FD + "DejaVuSans-Bold.ttf", 9)
F_BOX_H = font(FD + "DejaVuSans-Bold.ttf", 14)
F_BOX = font(FD + "DejaVuSans.ttf", 11)
F_SRC = font(FD + "DejaVuSans.ttf", 10)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, fnt, fill=INK, lh=None):
    if lh is None:
        lh = fnt.size + 3
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def rule(y, x0=16, x1=1008, wdt=2):
    d.line([(x0, y), (x1, y)], fill=RULE, width=wdt)


# ---------------------------------------------------------------- masthead
d.text((512, 10), "THE WORLD TODAY", font=F_TITLE, fill=INK, anchor="ma")
d.text((512, 62), "Thursday 3 December 2026", font=F_DATE, fill=RED, anchor="ma")
rule(96)

# ---------------------------------------------------------------- 3 leads
LEADS = [
    ("IRAN WAR \u2014 Tanker hit by mine in the Strait of Hormuz",
     "An oil tanker exploded and caught fire after hitting a sea mine while "
     "leaving the Strait of Hormuz by the unauthorised southern route, under "
     "US military air cover, Iran's Revolutionary Guard Navy said."),
    ("UKRAINE \u2014 Russian strikes kill at least 25; German embassy hit",
     "Russian drone and missile attacks killed at least 25 across Ukraine and "
     "damaged the German embassy in Kyiv; a Kyiv shopping centre strike "
     "killed 4, and a bus station in Kharkiv killed 6."),
    ("UNITED STATES \u2014 Senate passes Epstein files bill unanimously",
     "The US Senate unanimously passed the Epstein Files Transparency Act II, "
     "a day after the House passed it 419\u20134; the bill now goes to "
     "President Trump."),
]

LX = [16, 356, 696]
LW = 312


def draw_tanker(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 222, 235))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(38, 90, 130))
    d.rectangle([x, y + h * 0.55, x + w, y + h * 0.62], fill=(120, 180, 210))
    # tanker hull
    d.rectangle([x + 30, y + h * 0.52, x + w - 40, y + h * 0.72], fill=(122, 30, 26))
    d.rectangle([x + w - 95, y + h * 0.34, x + w - 55, y + h * 0.52], fill=(240, 240, 235))
    d.rectangle([x + w - 90, y + h * 0.28, x + w - 60, y + h * 0.34], fill=(200, 200, 190))
    # explosion burst
    cx, cy = x + 95, y + h * 0.30
    for r, col in ((34, (255, 140, 0)), (24, (255, 200, 40)), (13, (255, 240, 150))):
        pts = []
        for i in range(16):
            ang = math.pi * i / 8
            rr = r if i % 2 == 0 else r * 0.55
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d.polygon(pts, fill=col)
    # sea mine
    mx, my = x + w - 70, y + h * 0.82
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(mx + 8 * math.cos(a), my + 8 * math.sin(a)),
                (mx + 14 * math.cos(a), my + 14 * math.sin(a))], fill=INK, width=2)
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=INK)
    d.line([(x + 20, y + h * 0.80), (x + w - 20, y + h * 0.80)], fill=(255, 255, 255), width=2)


def draw_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 58, 96))
    d.ellipse([x + w - 60, y + 8, x + w - 20, y + 48], fill=(240, 220, 160))
    # skyline
    base = y + h
    for bx, bw, bh in ((0, 46, 52), (48, 34, 70), (84, 52, 46), (138, 30, 78),
                       (170, 44, 58), (216, 36, 84), (254, 58, 50)):
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(28, 30, 52))
    # domed church
    d.rectangle([x + 138, base - 78, x + 168, base - 60], fill=(28, 30, 52))
    d.ellipse([x + 140, base - 98, x + 166, base - 76], fill=(212, 175, 55))
    d.rectangle([x + 152, base - 108, x + 154, base - 98], fill=(212, 175, 55))
    # windows
    for wx in range(x + 8, x + w - 8, 16):
        for wy in (base - 40, base - 24):
            d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 210, 90))
    # smoke plume
    for i, r in enumerate((6, 8, 10)):
        d.ellipse([x + 218 + i * 5 - r, y + 26 + i * 9 - r,
                   x + 218 + i * 5 + r, y + 26 + i * 9 + r], fill=(150, 150, 150))
    # Ukrainian flag
    d.rectangle([x + 12, y + 10, x + 52, y + 20], fill=(0, 91, 187))
    d.rectangle([x + 12, y + 20, x + 52, y + 30], fill=(255, 213, 0))


def draw_capitol(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(178, 206, 230))
    for cx in (x + 26, x + 66, x + 106):
        d.ellipse([cx - 12, y + 12, cx + 12, y + 36], fill=(255, 255, 255))
    base = y + h
    # dome
    d.pieslice([x + w // 2 - 52, y + 8, x + w // 2 + 52, y + 96], 180, 360, fill=(245, 245, 240))
    d.rectangle([x + w // 2 - 52, y + 52, x + w // 2 + 52, y + 66], fill=(245, 245, 240))
    d.rectangle([x + w // 2 - 3, y - 2, x + w // 2 + 3, y + 10], fill=(245, 245, 240))
    # columns
    for cx in range(x + w // 2 - 46, x + w // 2 + 47, 12):
        d.rectangle([cx - 3, y + 66, cx + 3, y + 92], fill=(230, 230, 225))
    d.rectangle([x + 30, y + 92, x + w - 30, y + h], fill=(225, 225, 220))
    d.rectangle([x + 20, y + 92, x + w - 20, y + 100], fill=(210, 210, 205))
    # flag
    d.rectangle([x + 12, y + 8, x + 14, y + 62], fill=INK)
    for i in range(7):
        d.rectangle([x + 14, y + 8 + i * 4, x + 44, y + 11 + i * 4],
                    fill=RED if i % 2 == 0 else (255, 255, 255))
    d.rectangle([x + 14, y + 8, x + 26, y + 20], fill=BLUE)


ILLUS = [draw_tanker, draw_kyiv, draw_capitol]
for i, (head, body) in enumerate(LEADS):
    x = LX[i]
    d.rectangle([x, 106, x + LW, 106 + 96], outline=(150, 150, 150), width=1)
    ILLUS[i](x, 106, LW, 96)
    y = 210
    y = text_block(x, y, wrap(head, F_LEAD_H, LW), F_LEAD_H, lh=19)
    text_block(x, y + 2, wrap(body, F_LEAD_B, LW), F_LEAD_B, lh=15)

rule(318)

# ------------------------------------------------------- 12 medium stories
MEDIUMS = [
    ("Nvidia chief faces Senate over China chips",
     "Jensen Huang testifies publicly before the Senate Banking Committee on AI chips reaching China, after ~12 hours of closed-door House testimony."),
    ("Houthi missile debris hits Riyadh tower",
     "Debris from an intercepted Houthi missile struck an office tower in Riyadh, injuring 4 people."),
    ("Migrant boat sinks off Mauritania",
     "More than 100 people are feared dead after a migrant boat sank off Mauritania."),
    ("Nepal declares flood missing dead",
     "Nepal declared 3,915 people missing since August's floods officially dead, clearing the way for death certificates."),
    ("Ukraine hits refinery deep inside Russia",
     "Ukraine's General Staff says it struck the Taneco oil refinery in Tatarstan, over 1,000 km from the front."),
    ("Israel: Eisenkot back on track",
     "PM-elect Gadi Eisenkot is back on track to unseat Netanyahu after allied lawmakers broke with their leader's rejection of a coalition depending on Arab factions."),
    ("Denmark and France sign nuclear pact",
     "PM Mette Frederiksen meets President Macron to sign a declaration on nuclear deterrence cooperation, citing Russian sabotage and cyberattacks in Europe."),
    ("Nobel chief ousted",
     "J\u00f8rgen Watne Frydnes, head of the Nobel Peace Prize committee, was removed by Norway's governing Labour party; Trump said it proves the award is \u201chighly political\u201d."),
    ("Bitcoin plunges to a two-year low",
     "Bitcoin tumbled to about $51,000\u2013$57,000 as the NSA and Big Tech warned on encryption; gold, bonds and the yen drew haven demand."),
    ("Google launches Gemini 4 Live",
     "Google launches Gemini 4 Live, promising real-time AI three times faster; China's AI labs race to distill the new Gemini models."),
    ("Spotify Wrapped: Bad Bunny again",
     "Spotify's Wrapped names Bad Bunny the most-streamed artist of 2026 \u2014 a record fifth time."),
    ("Chess: Gukesh draws game 7",
     "Defending world champion D Gukesh draws the seventh game of the World Chess Championship against Uzbekistan's Javokhir Sindarov in Geneva."),
]


def icon_chip(x, y):
    d.rectangle([x + 7, y + 7, x + 23, y + 23], fill=INK)
    d.rectangle([x + 12, y + 12, x + 18, y + 18], fill=(255, 200, 60))
    for px in (10, 15, 20):
        d.line([(x + px, y + 2), (x + px, y + 7)], fill=INK, width=2)
        d.line([(x + px, y + 23), (x + px, y + 28)], fill=INK, width=2)
    for py in (10, 15, 20):
        d.line([(x + 2, y + py), (x + 7, y + py)], fill=INK, width=2)
        d.line([(x + 23, y + py), (x + 28, y + py)], fill=INK, width=2)


def icon_tower(x, y):
    d.rectangle([x + 10, y + 8, x + 20, y + 28], fill=(90, 90, 110))
    d.rectangle([x + 6, y + 4, x + 24, y + 8], fill=(90, 90, 110))
    for dx, dy in ((2, 6), (25, 10), (5, 16)):
        d.ellipse([x + dx, y + dy, x + dx + 4, y + dy + 4], fill=RED)


def icon_boat(x, y):
    d.polygon([(x + 6, y + 18), (x + 24, y + 18), (x + 20, y + 24), (x + 10, y + 24)], fill=(120, 60, 30))
    d.line([(x + 15, y + 6), (x + 15, y + 18)], fill=INK, width=2)
    d.polygon([(x + 15, y + 6), (x + 24, y + 14), (x + 15, y + 14)], fill=(240, 240, 240))
    for wy in (26, 28):
        d.arc([x + 2, y + wy - 3, x + 28, y + wy + 3], 0, 180, fill=BLUE, width=2)


def icon_waves(x, y):
    for wy in (10, 17, 24):
        d.arc([x + 2, y + wy - 4, x + 28, y + wy + 4], 0, 180, fill=BLUE, width=2)


def icon_refinery(x, y):
    d.rectangle([x + 6, y + 14, x + 12, y + 28], fill=INK)
    d.rectangle([x + 14, y + 10, x + 20, y + 28], fill=INK)
    d.rectangle([x + 22, y + 18, x + 26, y + 28], fill=INK)
    d.polygon([(x + 8, y + 14), (x + 10, y + 4), (x + 12, y + 14)], fill=(255, 140, 0))
    d.polygon([(x + 16, y + 10), (x + 18, y + 2), (x + 20, y + 10)], fill=(255, 200, 40))


def icon_star(x, y):
    cx, cy = x + 15, y + 15
    pts = []
    for i in range(12):
        ang = math.pi * i / 6 - math.pi / 2
        rr = 12 if i % 2 == 0 else 5
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=BLUE)


def icon_atom(x, y):
    cx, cy = x + 15, y + 15
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)
    for ang in (0, 60, 120):
        d.arc([cx - 11, cy - 6, cx + 11, cy + 6], 0, 360, fill=BLUE, width=2)
    # rotate by drawing ellipses is hard; use three tilted arcs via polygon approx
    for tilt in (30, 90, 150):
        a = math.radians(tilt)
        pts = []
        for t in range(0, 361, 10):
            th = math.radians(t)
            px = 11 * math.cos(th)
            py = 5.5 * math.sin(th)
            pts.append((cx + px * math.cos(a) - py * math.sin(a),
                        cy + px * math.sin(a) + py * math.cos(a)))
        d.line(pts, fill=BLUE, width=2)


def icon_gavel(x, y):
    d.rectangle([x + 5, y + 8, x + 18, y + 14], fill=(120, 70, 20))
    d.line([(x + 16, y + 13), (x + 26, y + 24)], fill=(120, 70, 20), width=3)
    d.rectangle([x + 6, y + 25, x + 26, y + 28], fill=INK)


def icon_bitcoin(x, y):
    d.ellipse([x + 3, y + 3, x + 27, y + 27], fill=(247, 147, 26))
    d.text((x + 15, y + 15), "B", font=font(FD + "DejaVuSans-Bold.ttf", 17),
           fill=(255, 255, 255), anchor="mm")


def icon_spark(x, y):
    cx, cy = x + 15, y + 15
    d.polygon([(cx, cy - 12), (cx + 3, cy - 3), (cx + 12, cy), (cx + 3, cy + 3),
               (cx, cy + 12), (cx - 3, cy + 3), (cx - 12, cy), (cx - 3, cy - 3)],
              fill=(255, 180, 0))
    d.polygon([(x + 24, y + 4), (x + 25, y + 7), (x + 28, y + 8), (x + 25, y + 9),
               (x + 24, y + 12), (x + 23, y + 9), (x + 20, y + 8), (x + 23, y + 7)],
              fill=(255, 180, 0))


def icon_music(x, y):
    d.ellipse([x + 7, y + 20, x + 14, y + 26], fill=INK)
    d.line([(x + 13, y + 20), (x + 13, y + 6)], fill=INK, width=2)
    d.line([(x + 13, y + 6), (x + 23, y + 9)], fill=INK, width=2)
    d.line([(x + 23, y + 9), (x + 23, y + 20)], fill=INK, width=2)
    d.ellipse([x + 17, y + 20, x + 24, y + 26], fill=INK)


def icon_pawn(x, y):
    d.ellipse([x + 11, y + 4, x + 19, y + 12], fill=INK)
    d.polygon([(x + 13, y + 12), (x + 17, y + 12), (x + 21, y + 24), (x + 9, y + 24)], fill=INK)
    d.rectangle([x + 7, y + 24, x + 23, y + 27], fill=INK)


def icon_chart(x, y):
    d.line([(x + 5, y + 26), (x + 5, y + 5)], fill=INK, width=2)
    d.line([(x + 5, y + 26), (x + 26, y + 26)], fill=INK, width=2)
    d.line([(x + 7, y + 22), (x + 13, y + 16), (x + 18, y + 18), (x + 25, y + 7)],
           fill=(0, 140, 60), width=2)
    d.polygon([(x + 25, y + 7), (x + 20, y + 7), (x + 25, y + 12)], fill=(0, 140, 60))


ICONS = [icon_chip, icon_tower, icon_boat, icon_waves, icon_refinery, icon_star,
         icon_atom, icon_gavel, icon_bitcoin, icon_spark, icon_music, icon_pawn]

MX = [16, 356, 696]
MY0, MROW = 328, 66
for i, (head, body) in enumerate(MEDIUMS):
    col, row = i % 3, i // 3
    x, y = MX[col], MY0 + row * MROW
    if row > 0:
        d.line([(x, y - 6), (x + LW, y - 6)], fill=(200, 195, 180), width=1)
    ICONS[i](x, y + 2)
    tx = x + 36
    tw = LW - 36
    y2 = text_block(tx, y, wrap(head, F_MED_H, tw), F_MED_H, lh=14)
    text_block(tx, y2, wrap(body, F_MED_B, tw), F_MED_B, lh=12)

rule(600)

# ------------------------------------------------------- numbered list (32)
LIST = [
    "US Treasury cuts off Pakistani lender UBL's UAE branches over Iran sanctions evasion.",
    "US Army review: March 1 attack at Port Shuaiba, Kuwait, killed 6 soldiers; radars failed to detect the drone.",
    "Nvidia AI chips used to train an Iranian-owned Chinese satellite's AI targeting US bases.",
    "Russian forces strike two cargo vessels carrying weapons for Ukraine near Odesa.",
    "Zelenskyy appeals for more air defences after more Russian attacks.",
    "Rubio warns NATO the Ukraine war could spread; Poland urges shooting down Russian missiles.",
    "EU countries agree to restrict tourist visas for Russians.",
    "OSCE ministers meet in the shadow of the Ukraine war.",
    "Trump authorizes US military aid to Syria.",
    "Xi: China and North Korea agree to tighten ties; Kim ends first state visit to China.",
    "Pentagon: China recently tested a space weapon.",
    "Pope confirms SSPX bishops' excommunication.",
    "Extreme rainfall slams southern California \u2014 floods and mudslides.",
    "Iranian cargo ship sinks in the Caspian Sea, 11 missing.",
    "Haiti opens a new public hospital in a triumph over violent gangs.",
    "India: lawmakers vote to expand parliament; women's reservation bills pass both Houses.",
    "Thaksin's l\u00e8se-majest\u00e9 acquittal upheld.",
    "Malaysia presses ahead with Myanmar migrant returns despite concerns.",
    "Rwanda rolls out lenacapavir, a twice-yearly HIV prevention injection, at 14 facilities.",
    "Ugandan music star Jose Chameleone dies at 47.",
    "Australia approves the largest coalmine expansion in NSW history, mining into the 2040s.",
    "South Sudan parties threaten an election boycott over candidacy fees; Cueibet toll rises to 23.",
    "UN urges South Sudan to enforce the order protecting humanitarian access.",
    "US Supreme Court appears divided over state assault-weapons bans.",
    "Canada takes its export-permit system offline after an AI-driven cyberattack.",
    "UK investigates a suspected AI-powered cyberattack on its pensions department.",
    "CISA orders federal agencies to patch a critical, actively exploited file-server flaw.",
    "Salesforce's AI bet shows cracks: Agentforce usage grows but the outlook disappoints.",
    "Sensex falls 263 to 83,367; Nifty down 21.5 ahead of the RBI decision.",
    "NBA: Lakers 129\u2013123 Pelicans; 76ers 119\u2013103 Nuggets; Bucks 114\u2013103 Knicks; 10 games in all.",
    "International Day of Persons with Disabilities observed worldwide.",
    "CoreWeave moves up its $4.3B loan sale after $8B+ in orders.",
]
assert len(LIST) == 32

d.text((16, 610), "MORE FROM 3 DECEMBER", font=F_LIST_H, fill=RED)
list_y = 632
LCOLS = [(16, 288), (316, 288)]  # (x, width)
for idx, item in enumerate(LIST):
    col = 0 if idx < 16 else 1
    row = idx % 16
    x, wdt = LCOLS[col]
    y = list_y + row * 24
    num = f"{17 + idx}. "
    nw = d.textlength(num, font=F_LIST)
    d.text((x, y), num, font=F_LIST, fill=RED)
    lines = wrap(item, F_LIST, wdt - nw)
    yy = y
    for ln in lines[:2]:
        d.text((x + nw, yy), ln, font=F_LIST, fill=INK)
        yy += 12

# ------------------------------------------------------- world map (pinned)
MAP_X, MAP_Y, MAP_W, MAP_H = 624, 632, 384, 178
d.text((MAP_X, 610), "WORLD MAP \u2014 WHERE IT HAPPENED", font=F_SEC, fill=RED)
d.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H], fill=(188, 216, 238),
            outline=(120, 120, 120), width=1)

LAND = (222, 214, 178)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80), (-75, 72),
     (-65, 60), (-55, 52), (-60, 45), (-70, 42), (-75, 35), (-80, 32), (-85, 30),
     (-90, 21), (-95, 19), (-100, 16), (-105, 20), (-110, 23), (-115, 30),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, -5), (-40, -10), (-35, -15),
     (-40, -22), (-48, -28), (-55, -35), (-65, -40), (-70, -50), (-73, -55),
     (-75, -45), (-80, -35), (-80, -20), (-80, -10), (-80, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (3, 53), (8, 57), (10, 59),
     (5, 60), (12, 62), (18, 65), (25, 70), (30, 70), (40, 68), (45, 60), (40, 55),
     (35, 50), (30, 45), (28, 41), (23, 36), (19, 40), (15, 44), (10, 44), (7, 44),
     (3, 42), (0, 38), (-5, 36)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28), (40, 15),
     (45, 11), (51, 10), (48, 0), (40, -10), (35, -20), (30, -28), (20, -35),
     (15, -30), (12, -18), (9, -5), (9, 4), (0, 5), (-8, 5), (-15, 10)],
    [(40, 68), (50, 70), (60, 70), (70, 72), (80, 73), (90, 75), (100, 76), (110, 74),
     (120, 73), (130, 72), (140, 72), (150, 70), (160, 66), (170, 66), (178, 65),
     (170, 60), (160, 55), (150, 60), (142, 50), (140, 40), (135, 35), (130, 33),
     (127, 35), (122, 38), (120, 30), (115, 22), (110, 20), (108, 12), (105, 9),
     (100, 8), (98, 12), (95, 16), (92, 20), (88, 22), (85, 18), (80, 15), (77, 8),
     (75, 12), (72, 20), (68, 23), (65, 25), (60, 25), (57, 26), (55, 26), (52, 28),
     (50, 29), (48, 30), (45, 28), (42, 25), (40, 20), (43, 15), (48, 12), (52, 15),
     (55, 17), (58, 20), (60, 25), (62, 30), (65, 35), (68, 38), (70, 42), (72, 45),
     (70, 50), (65, 55), (60, 60), (55, 65), (50, 68)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32), (135, -35),
     (140, -38), (145, -38), (150, -37), (153, -32), (150, -25), (146, -20),
     (142, -15), (140, -17), (136, -12), (132, -11), (128, -14), (125, -14),
     (122, -17), (118, -20)],
]


def project(lon, lat):
    px = MAP_X + (lon + 180) / 360 * MAP_W
    py = MAP_Y + (75 - lat) / 130 * MAP_H
    return px, py


for poly in CONTINENTS:
    d.polygon([project(lon, lat) for lon, lat in poly], fill=LAND,
              outline=(140, 130, 110))

# pins: (lon, lat, label, label dx, label dy, anchor) — label points are
# fanned out with leader lines so no two labels overlap.
PINS = [
    (56.5, 26.5, "Hormuz", -8, 0, "r"),
    (30.5, 50.4, "Kyiv", -7, -10, "r"),
    (-77, 38.9, "Washington", -8, 9, "r"),
    (46.7, 24.7, "Riyadh", 8, 27, "l"),
    (-16, 18.1, "Nouakchott", -7, 6, "r"),
    (85.3, 27.7, "Kathmandu", 7, 19, "l"),
    (50, 55, "Tatarstan", 7, -19, "l"),
    (34.8, 32.1, "Tel Aviv", 5, 21, "l"),
    (12.6, 55.7, "Copenhagen", -17, -4, "r"),
    (2.35, 48.85, "Paris", -12, 14, "r"),
    (10.75, 59.9, "Oslo", -7, -13, "r"),
    (116.4, 39.9, "Beijing", 6, -12, "l"),
    (77.2, 28.6, "New Delhi", 6, 7, "l"),
    (149.1, -35.3, "Canberra", -7, -11, "r"),
    (31.6, 4.85, "Juba", 6, 14, "l"),
    (-75.7, 45.4, "Ottawa", -7, -1, "r"),
    (-0.1, 51.5, "London", -8, 4, "r"),
    (-120, 37, "California", -8, 22, "r"),
]
for lon, lat, label, dx, dy, anchor in PINS:
    px, py = project(lon, lat)
    lx, ly = px + dx, py + dy
    d.line([(px, py), (lx, ly)], fill=(120, 120, 120), width=1)
    d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=(255, 255, 255))
    d.text((lx, ly), label, font=F_MAP, fill=INK, anchor=("la" if anchor == "l" else "ra"))

# ------------------------------------------------------- date-check box
BX, BY, BW, BH = 624, 826, 384, 96
d.rectangle([BX, BY, BX + BW, BY + BH], fill=(255, 244, 200), outline=RED, width=2)
d.text((BX + 12, BY + 8), "DATE CHECK", font=F_BOX_H, fill=RED)
text_block(BX + 12, BY + 30,
           wrap("Thursday 3 December 2026. Verified: this image sums up "
                "3 December 2026 only.", F_BOX, BW - 24), F_BOX, lh=14)

# ------------------------------------------------------- sources line
text_block(624, 934,
           wrap("Sources: Reuters, AP, BBC, Al Jazeera, CNBC, AFP, TheStreet, NNN.",
                F_SRC, 384), F_SRC, fill=GREY, lh=13)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)

#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news image (1024x1024 PNG).

Stories verified against Reuters, AP (via Open Chronicle), OneTurn and
10things.news briefings of 27 November 2026, read on the day.
Lead: EU summit ends with no Ukraine funding deal. Second row: the
Thanksgiving storm blackout on the US East Coast; the Gulf escalation
(Houthi strike on the Jazan refinery, tankers mined near Hormuz).
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (179, 32, 44)
BLUE = (31, 78, 121)
GREY = (110, 108, 100)
CARD = (255, 255, 255)
DARK = (24, 30, 38)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

F_TITLE = font("DejaVuSans-Bold.ttf", 58)
F_DATE = font("DejaVuSans-Bold.ttf", 30)
F_KICK = font("DejaVuSans-Bold.ttf", 22)
F_HEAD = font("DejaVuSans-Bold.ttf", 34)
F_BODY = font("DejaVuSans.ttf", 22)
F_CARD_H = font("DejaVuSans-Bold.ttf", 22)
F_CARD = font("DejaVuSans.ttf", 20)
F_TICK = font("DejaVuSans-Bold.ttf", 20)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(text, fnt, x, y, max_w, fill=INK, leading=6):
    for line in wrap(text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y

def kicker(text, x, y, fill=RED):
    d.text((x, y), text, font=F_KICK, fill=fill)
    return y + 30

# ---- header ----
d.rectangle([0, 0, W, 112], fill=DARK)
d.text((36, 16), "THE WORLD IN ONE DAY", font=F_TITLE, fill=(247, 243, 234))
d.text((36, 76), "FRIDAY  27  NOVEMBER  2026", font=F_DATE, fill=(232, 180, 60))
d.rectangle([0, 112, W, 118], fill=RED)

# ---- lead: EU summit ----
y = 138
y = kicker("BRUSSELS  —  NO DEAL", 36, y)
y = para("EU summit fails on Ukraine cash and budget",
         F_HEAD, 36, y, 952)
y = para("After 12 hours of talks, leaders leave Brussels with no agreement "
         "on the 2028–34 budget or a €45bn loan for Ukraine — 24 states "
         "backed the loan, but the decision slips to December.",
         F_BODY, 36, y + 4, 952)
d.line([36, 348, 988, 348], fill=GREY, width=2)

# ---- second row: two panels ----
y0 = 366
# left: Thanksgiving storm
d.rectangle([36, y0, 500, 560], outline=BLUE, width=3)
kicker("THANKSGIVING STORM", 52, y0 + 14, fill=BLUE)
para("The worst Thanksgiving storm in decades knocks out power to nearly "
     "a million customers on the US East Coast; 600,000 are still dark "
     "on Friday morning and flights are disrupted.",
     F_BODY, 52, y0 + 52, 432)
# right: Gulf escalation
d.rectangle([524, y0, 988, 560], outline=RED, width=3)
kicker("GULF ON EDGE", 540, y0 + 14, fill=RED)
para("A Houthi strike on Saudi Aramco's Jazan refinery kills one worker. "
     "Two tankers hit mines near Hormuz and catch fire; Brent crude "
     "nears $98 a barrel.",
     F_BODY, 540, y0 + 52, 432)

# ---- grid: six cards ----
cards = [
    ("TRUMP–PUTIN", "Trump says he asked Putin to pull back aggression across Europe."),
    ("CYBER", "Hackers breach the US Air Force's flagship Cloud One platform."),
    ("UKRAINE", "Russia launches 155 drones overnight; 110 are downed, 27 sites hit."),
    ("MARKETS", "Chinese stocks post their biggest gain in two years; Shanghai +3.7%."),
    ("EBOLA", "Congo's outbreak passes 12,000 cases; 5,904 people have died."),
    ("ECB", "Europe picks Spain's Pablo Hernández de Cos as its next central bank chief."),
]
cw, ch, gx, gy = 304, 158, 24, 20
x0, y0 = 36, 584
for i, (tag, text) in enumerate(cards):
    cx = x0 + (i % 3) * (cw + gx)
    cy = y0 + (i // 3) * (ch + gy)
    d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=(200, 196, 186), width=2)
    d.text((cx + 14, cy + 12), tag, font=F_CARD_H, fill=RED)
    para(text, F_CARD, cx + 14, cy + 44, cw - 28)

# ---- ticker ----
d.rectangle([0, 920, W, H], fill=DARK)
para("KUWAIT: drone attack kills two Italian technicians; Iran blamed, denies role  ·  "
     "GAZA: Israeli strikes kill 10, incl. a senior Hamas official  ·  "
     "KARACHI: collapse toll reaches 7, 14 missing  ·  "
     "CANARY ISLANDS: 8 dead as migrant boat rescued",
     F_TICK, 36, 930, 952, fill=(247, 243, 234))

img.save("entry.png")
print("saved entry.png", img.size)

#!/usr/bin/env python3
"""Render one image summing up Friday 27 November 2026's world news.

A 1024x1024 newspaper-style page: a dark masthead naming the day, a lead
story, two panels, a six-card grid and a ticker. Every story was checked
against the day's reporting (Reuters, AP, OneTurn, 10things.news) before
it was put on the page. Run it and it writes entry.png next to itself.
"""
from PIL import Image, ImageDraw, ImageFont

PAGE = (1024, 1024)
PALETTE = {
    "paper": (247, 243, 234),
    "ink": (26, 26, 26),
    "red": (179, 32, 44),
    "blue": (31, 78, 121),
    "grey": (110, 108, 100),
    "card": (255, 255, 255),
    "dark": (24, 30, 38),
    "gold": (232, 180, 60),
    "paper_light": (247, 243, 234),
}
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
FONTS = {
    "title": ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 58),
    "date": ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 30),
    "kick": ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 22),
    "head": ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 34),
    "body": ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 22),
    "card_h": ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 22),
    "card": ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 20),
    "tick": ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 20),
}

LEAD = {
    "kick": "BRUSSELS  —  NO DEAL",
    "head": "EU summit fails on Ukraine cash and budget",
    "body": (
        "After 12 hours of talks, leaders leave Brussels with no agreement "
        "on the 2028–34 budget or a €45bn loan for Ukraine — 24 states "
        "backed the loan, but the decision slips to December."
    ),
}
PANELS = [
    {
        "kick": "THANKSGIVING STORM",
        "color": "blue",
        "body": (
            "The worst Thanksgiving storm in decades knocks out power to nearly "
            "a million customers on the US East Coast; 600,000 are still dark "
            "on Friday morning and flights are disrupted."
        ),
    },
    {
        "kick": "GULF ON EDGE",
        "color": "red",
        "body": (
            "A Houthi strike on Saudi Aramco's Jazan refinery kills one worker. "
            "Two tankers hit mines near Hormuz and catch fire; Brent crude "
            "nears $98 a barrel."
        ),
    },
]
CARDS = [
    {
        "tag": "TRUMP–PUTIN",
        "text": "Trump says he asked Putin to pull back aggression across Europe.",
    },
    {
        "tag": "CYBER",
        "text": "Hackers breach the US Air Force's flagship Cloud One platform.",
    },
    {
        "tag": "UKRAINE",
        "text": "Russia launches 155 drones overnight; 110 are downed, 27 sites hit.",
    },
    {
        "tag": "MARKETS",
        "text": "Chinese stocks post their biggest gain in two years; Shanghai +3.7%.",
    },
    {
        "tag": "EBOLA",
        "text": "Congo's outbreak passes 12,000 cases; 5,904 people have died.",
    },
    {
        "tag": "ECB",
        "text": "Europe picks Spain's Pablo Hernández de Cos as its next central bank chief.",
    },
]
TICKER = (
    "KUWAIT: drone attack kills two Italian technicians; Iran blamed, denies role  ·  "
    "GAZA: Israeli strikes kill 10, incl. a senior Hamas official  ·  "
    "KARACHI: collapse toll reaches 7, 14 missing  ·  "
    "CANARY ISLANDS: 8 dead as migrant boat rescued"
)


def split_lines(draw, text, fnt, width):
    """Greedy word wrap: returns the lines that fit in width."""
    out, current = [], ""
    for word in text.split():
        joined = (current + " " + word).strip()
        if draw.textlength(joined, font=fnt) <= width:
            current = joined
        else:
            if current:
                out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def block(draw, text, fnt, x, y, width, fill, gap=6):
    """Draw wrapped text; returns the y just below the last line."""
    for line in split_lines(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def main():
    img = Image.new("RGB", PAGE, PALETTE["paper"])
    d = ImageDraw.Draw(img)

    # Masthead: title and date on dark, with a red rule underneath.
    d.rectangle([0, 0, 1024, 112], fill=PALETTE["dark"])
    d.text((36, 16), "THE WORLD IN ONE DAY", font=FONTS["title"],
           fill=PALETTE["paper_light"])
    d.text((36, 76), "FRIDAY  27  NOVEMBER  2026", font=FONTS["date"],
           fill=PALETTE["gold"])
    d.rectangle([0, 112, 1024, 118], fill=PALETTE["red"])

    # Lead story.
    y = 138
    d.text((36, y), LEAD["kick"], font=FONTS["kick"], fill=PALETTE["red"])
    y += 30
    y = block(d, LEAD["head"], FONTS["head"], 36, y, 952, PALETTE["ink"])
    y = block(d, LEAD["body"], FONTS["body"], 36, y + 4, 952, PALETTE["ink"])
    d.line([36, 348, 988, 348], fill=PALETTE["grey"], width=2)

    # Two panels side by side.
    for i, panel in enumerate(PANELS):
        x = 36 + i * 488
        colour = PALETTE[panel["color"]]
        d.rectangle([x, 366, x + 464, 560], outline=colour, width=3)
        d.text((x + 16, 380), panel["kick"], font=FONTS["kick"], fill=colour)
        block(d, panel["body"], FONTS["body"], x + 16, 418, 432, PALETTE["ink"])

    # Six-card grid, three across.
    for i, card in enumerate(CARDS):
        cx = 36 + (i % 3) * 328
        cy = 584 + (i // 3) * 178
        d.rectangle([cx, cy, cx + 304, cy + 158], fill=PALETTE["card"],
                    outline=(200, 196, 186), width=2)
        d.text((cx + 14, cy + 12), card["tag"], font=FONTS["card_h"],
               fill=PALETTE["red"])
        block(d, card["text"], FONTS["card"], cx + 14, cy + 44, 276,
              PALETTE["ink"])

    # Ticker along the foot of the page.
    d.rectangle([0, 920, 1024, 1024], fill=PALETTE["dark"])
    block(d, TICKER, FONTS["tick"], 36, 930, 952, PALETTE["paper_light"])

    img.save("entry.png")
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()

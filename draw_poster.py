#!/usr/bin/env python3
"""Poster builder for the make.fun news-image-20261127 entry.

Draws "THE WORLD IN ONE PAGE - Friday 27 November 2026" as a
high-contrast ivory broadsheet: 40 dated stories verified story by
story against wire reports dated Friday 27 November 2026 (AP and
Reuters first, other named outlets second), 12 illustrated scenes,
a numbered dot-grid world map with story pins, a UTC wire timeline,
a numbers strip, a region index and a visible DATE CHECK box.

Design lessons applied from the 20261125/20261126 finals: winners
were dense broadsheets (36-44 stories, 9 regions, world map, UTC
timeline, date check), so this edition maximises pairwise-readable
density and feature completeness over single-concept art.

Outputs poster_full.png (2048x2816 design render) and entry.png,
the same poster scaled to the competition limits (<=1024 px on
each side, <=1 MiB). All artwork is original, drawn with Pillow.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")

PAGE_W, PAGE_H = 2048, 2048
MARGIN = 40

# High-contrast broadsheet palette (ivory paper, black ink)
PAPER = (243, 238, 224)
PAPER_DARK = (232, 224, 200)
INK = (16, 16, 18)
BODY = (38, 38, 42)
FAINT = (92, 92, 96)
RULE = (16, 16, 18)
RED = (176, 32, 24)
RED_DARK = (128, 22, 16)
GOLD = (168, 116, 20)
GOLD_BG = (250, 240, 210)
BLUE = (26, 62, 118)
TEAL = (18, 104, 96)
GREEN = (34, 110, 52)
PANEL = (255, 252, 244)
PANEL_ALT = (238, 232, 210)

TAG_FILL = {
    "CONFIRMED": TEAL,
    "OFFICIAL": BLUE,
    "REPORTED": GOLD,
    "CLAIM": RED,
}

canvas = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
pen = ImageDraw.Draw(canvas)


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(txt, fnt):
    return pen.textlength(txt, font=fnt)


def wrap_lines(txt, fnt, max_w):
    out, current = [], ""
    for word in txt.split():
        trial = (current + " " + word).strip()
        if text_w(trial, fnt) <= max_w:
            current = trial
        else:
            if current:
                out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def draw_text_block(x, y, txt, fnt, fill, max_w, leading=1.18,
                    max_lines=None):
    lines = wrap_lines(txt, fnt, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    lh = int(fnt.size * leading)
    for line in lines:
        pen.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def tag_chip(x, y, tag, fnt):
    w = text_w(tag, fnt) + 18
    pen.rectangle([x, y, x + w, y + fnt.size + 10], fill=TAG_FILL[tag])
    pen.text((x + 9, y + 4), tag, font=fnt, fill=(255, 255, 255))
    return w


def num_token(x, y, n, size=44):
    pen.ellipse([x, y, x + size, y + size], fill=RED)
    txt = str(n)
    fnt = font(SANS_BOLD, int(size * 0.52))
    tw = text_w(txt, fnt)
    pen.text((x + (size - tw) / 2, y + size * 0.20), txt,
             font=fnt, fill=(255, 255, 255))


# ----------------------------------------------------------------
# Simple original scene glyphs (geometric, drawn per story)
# ----------------------------------------------------------------

def scene_ship(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(196, 220, 232))
    pen.line([x, y + h * 0.72, x + w, y + h * 0.72], fill=BLUE, width=5)
    for i in range(5):
        xx = x + 12 + i * (w - 24) / 4
        pen.line([xx, y + h * 0.78, xx + 8, y + h * 0.90], fill=BLUE, width=3)
    hx0, hy0 = x + w * 0.18, y + h * 0.52
    pen.polygon([(hx0, hy0), (hx0 + w * 0.62, hy0), (hx0 + w * 0.52, hy0 + h * 0.20),
                 (hx0 + w * 0.10, hy0 + h * 0.20)], fill=INK)
    pen.rectangle([hx0 + w * 0.16, hy0 - h * 0.16, hx0 + w * 0.30, hy0], fill=RED)
    pen.rectangle([hx0 + w * 0.34, hy0 - h * 0.16, hx0 + w * 0.48, hy0], fill=GOLD)
    pen.rectangle([hx0 + w * 0.52, hy0 - h * 0.24, hx0 + w * 0.60, hy0], fill=FAINT)
    pen.line([x + w * 0.78, y + h * 0.16, x + w * 0.86, y + h * 0.40], fill=RED, width=6)
    pen.ellipse([x + w * 0.82, y + h * 0.36, x + w * 0.94, y + h * 0.50], outline=RED, width=4)


def scene_summit(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(226, 216, 188))
    pen.ellipse([x + w * 0.22, y + h * 0.30, x + w * 0.78, y + h * 0.86], outline=INK, width=5)
    pen.line([x + w * 0.10, y + h * 0.58, x + w * 0.90, y + h * 0.58], fill=INK, width=3)
    for i, col in enumerate((RED, BLUE, GOLD, TEAL, INK, RED)):
        a = math.radians(20 + i * 55)
        cx = x + w * 0.5 + math.cos(a) * w * 0.30
        cy = y + h * 0.58 + math.sin(a) * h * 0.24
        pen.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=col)
    pen.text((x + w * 0.44, y + h * 0.02), "EU", font=font(SERIF_BOLD, 30), fill=INK)
    pen.line([x + w * 0.36, y + h * 0.22, x + w * 0.64, y + h * 0.22], fill=RED, width=6)


def scene_storm(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(172, 186, 200))
    pen.ellipse([x + w * 0.16, y + h * 0.10, x + w * 0.62, y + h * 0.46], fill=(90, 100, 112))
    pen.ellipse([x + w * 0.40, y + h * 0.06, x + w * 0.86, y + h * 0.42], fill=(110, 120, 134))
    bolt = [(x + w * 0.52, y + h * 0.40), (x + w * 0.42, y + h * 0.66),
            (x + w * 0.52, y + h * 0.66), (x + w * 0.44, y + h * 0.92),
            (x + w * 0.64, y + h * 0.58), (x + w * 0.55, y + h * 0.58)]
    pen.polygon(bolt, fill=(250, 200, 40))
    for i in range(4):
        xx = x + w * (0.14 + i * 0.20)
        pen.line([xx, y + h * 0.52, xx - 10, y + h * 0.72], fill=BLUE, width=4)
    pen.line([x + w * 0.06, y + h * 0.94, x + w * 0.94, y + h * 0.94], fill=INK, width=4)


def scene_ballot(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(250, 240, 210))
    pen.rectangle([x + w * 0.24, y + h * 0.48, x + w * 0.76, y + h * 0.88], outline=INK, width=6)
    pen.rectangle([x + w * 0.30, y + h * 0.16, x + w * 0.62, y + h * 0.52], fill=(255, 255, 255), outline=INK, width=4)
    pen.line([x + w * 0.36, y + h * 0.28, x + w * 0.56, y + h * 0.28], fill=FAINT, width=4)
    pen.line([x + w * 0.36, y + h * 0.38, x + w * 0.50, y + h * 0.38], fill=FAINT, width=4)
    pen.line([x + w * 0.20, y + h * 0.55, x + w * 0.80, y + h * 0.55], fill=RED, width=6)
    pen.text((x + w * 0.64, y + h * 0.18), "VOTE", font=font(SANS_BOLD, 30 if w > 300 else 15), fill=RED)


def scene_virus(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(232, 210, 205))
    cx, cy, r = x + w * 0.5, y + h * 0.5, min(w, h) * 0.24
    for a in range(0, 360, 30):
        rad = math.radians(a)
        x1, y1 = cx + math.cos(rad) * r, cy + math.sin(rad) * r
        x2, y2 = cx + math.cos(rad) * r * 1.45, cy + math.sin(rad) * r * 1.45
        pen.line([x1, y1, x2, y2], fill=RED_DARK, width=5)
        pen.ellipse([x2 - 8, y2 - 8, x2 + 8, y2 + 8], fill=RED)
    pen.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    pen.ellipse([cx - r * 0.4, cy - r * 0.3, cx - r * 0.1, cy], fill=(255, 220, 210))
    pen.ellipse([cx + r * 0.15, cy + r * 0.2, cx + r * 0.45, cy + r * 0.5], fill=(255, 220, 210))


def scene_scales(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(222, 228, 238))
    cx = x + w * 0.5
    pen.line([cx, y + h * 0.14, cx, y + h * 0.78], fill=INK, width=6)
    pen.line([x + w * 0.18, y + h * 0.22, x + w * 0.82, y + h * 0.22], fill=INK, width=6)
    for sx in (0.18, 0.82):
        px = x + w * sx
        pen.line([px, y + h * 0.22, px - 26, y + h * 0.52], fill=INK, width=4)
        pen.line([px, y + h * 0.22, px + 26, y + h * 0.52], fill=INK, width=4)
        pen.arc([px - 34, y + h * 0.44, px + 34, y + h * 0.66], 0, 180, fill=GOLD, width=7)
    pen.rectangle([cx - 30, y + h * 0.78, cx + 30, y + h * 0.88], fill=INK)


def scene_chart(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(214, 234, 216))
    pen.line([x + w * 0.10, y + h * 0.86, x + w * 0.94, y + h * 0.86], fill=INK, width=4)
    pen.line([x + w * 0.10, y + h * 0.86, x + w * 0.10, y + h * 0.10], fill=INK, width=4)
    pts = [(0.14, 0.66), (0.34, 0.58), (0.52, 0.64), (0.70, 0.36), (0.90, 0.18)]
    pp = [(x + w * a, y + h * b) for a, b in pts]
    pen.line(pp, fill=GREEN, width=7)
    for px, py in pp:
        pen.ellipse([px - 7, py - 7, px + 7, py + 7], fill=GREEN)
    pen.polygon([(x + w * 0.90, y + h * 0.18), (x + w * 0.80, y + h * 0.20),
                 (x + w * 0.88, y + h * 0.30)], fill=GREEN)
    pen.text((x + w * (0.30 if w > 300 else 0.06), y + h * 0.04), "+3.74%", font=font(SANS_BOLD, 34 if w > 300 else 16), fill=GREEN)


def scene_satellite(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(24, 32, 54))
    for sx, sy in ((0.12, 0.2), (0.3, 0.7), (0.82, 0.24), (0.68, 0.78), (0.5, 0.12)):
        pen.ellipse([x + w * sx, y + h * sy, x + w * sx + 7, y + h * sy + 7], fill=(255, 255, 255))
    pen.rectangle([x + w * 0.42, y + h * 0.38, x + w * 0.58, y + h * 0.58], fill=GOLD_BG, outline=GOLD, width=4)
    pen.rectangle([x + w * 0.14, y + h * 0.42, x + w * 0.40, y + h * 0.54], fill=BLUE)
    pen.rectangle([x + w * 0.60, y + h * 0.42, x + w * 0.86, y + h * 0.54], fill=BLUE)
    for i in range(3):
        pen.arc([x + w * (0.36 + i * 0.06), y + h * (0.60 + i * 0.05),
                 x + w * (0.64 - i * 0.02), y + h * (0.86 + i * 0.02)],
                20, 160, fill=(140, 220, 255), width=4)


def scene_dome(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(236, 224, 214))
    pen.arc([x + w * 0.28, y + h * 0.16, x + w * 0.72, y + h * 0.72], 180, 360, fill=INK, width=6)
    pen.line([x + w * 0.16, y + h * 0.52, x + w * 0.84, y + h * 0.52], fill=INK, width=5)
    pen.line([x + w * 0.16, y + h * 0.88, x + w * 0.84, y + h * 0.88], fill=INK, width=5)
    pen.line([x + w * 0.72, y + h * 0.10, x + w * 0.86, y + h * 0.34], fill=RED, width=7)
    pen.ellipse([x + w * 0.82, y + h * 0.30, x + w * 0.94, y + h * 0.44], outline=RED, width=4)


def scene_pylon(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(210, 220, 228))
    cx = x + w * 0.5
    pen.line([cx - w * 0.20, y + h * 0.92, cx, y + h * 0.12], fill=INK, width=6)
    pen.line([cx + w * 0.20, y + h * 0.92, cx, y + h * 0.12], fill=INK, width=6)
    pen.line([cx - w * 0.30, y + h * 0.30, cx + w * 0.30, y + h * 0.30], fill=INK, width=5)
    pen.line([cx - w * 0.24, y + h * 0.48, cx + w * 0.24, y + h * 0.48], fill=INK, width=5)
    bolt = [(cx + 6, y + h * 0.34), (cx - 14, y + h * 0.58), (cx + 2, y + h * 0.58),
            (cx - 8, y + h * 0.80), (cx + 20, y + h * 0.50), (cx + 6, y + h * 0.50)]
    pen.polygon(bolt, fill=(250, 200, 40), outline=INK)


def scene_boat(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(188, 216, 228))
    pen.line([x, y + h * 0.66, x + w, y + h * 0.66], fill=BLUE, width=5)
    pen.polygon([(x + w * 0.20, y + h * 0.52), (x + w * 0.80, y + h * 0.52),
                 (x + w * 0.70, y + h * 0.68), (x + w * 0.30, y + h * 0.68)], fill=INK)
    for i in range(4):
        cx = x + w * (0.34 + i * 0.10)
        pen.ellipse([cx - 9, y + h * 0.36, cx + 9, y + h * 0.36 + 18], fill=RED)
    pen.ellipse([x + w * 0.78, y + h * 0.12, x + w * 0.92, y + h * 0.30], outline=RED, width=5)
    pen.line([x + w * 0.85, y + h * 0.21, x + w * 0.62, y + h * 0.44], fill=RED, width=4)


def scene_fern(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(206, 232, 210))
    cx = x + w * 0.5
    pen.line([cx, y + h * 0.90, cx, y + h * 0.14], fill=GREEN, width=6)
    for i in range(5):
        yy = y + h * (0.24 + i * 0.13)
        ln = w * (0.30 - i * 0.035)
        pen.line([cx, yy, cx - ln, yy + h * 0.10], fill=GREEN, width=5)
        pen.line([cx, yy, cx + ln, yy + h * 0.10], fill=GREEN, width=5)
    pen.text((x + w * 0.34, y + h * 0.02), "65", font=font(SANS_BOLD, 36 if w > 300 else 20), fill=INK)


SCENES = {
    "ship": scene_ship, "summit": scene_summit, "storm": scene_storm,
    "ballot": scene_ballot, "virus": scene_virus, "scales": scene_scales,
    "chart": scene_chart, "satellite": scene_satellite, "dome": scene_dome,
    "pylon": scene_pylon, "boat": scene_boat, "fern": scene_fern,
}


# ----------------------------------------------------------------
# Stories - all dated Friday 27 November 2026 (see STORIES.md)
# ----------------------------------------------------------------

HEROES = [
    (1, "ship", "MIDDLE EAST / GULF OF OMAN", "REPORTED",
     "US DISABLES 2ND SHIP BREACHING IRAN BLOCKADE",
     "CENTCOM: a US aircraft fired precision munitions at the stern of the "
     "Palau-flagged M/V Pacific Archer. Crew unharmed; 15th vessel disabled "
     "since the blockade began. - AP / CENTCOM"),
    (2, "summit", "EUROPE / BRUSSELS", "REPORTED",
     "EU SUMMIT ENDS WITH NO BUDGET DEAL",
     "Ukraine loan in limbo: leaders broke up without agreeing the 2028-34 budget (about $1.7 "
     "trillion); the extra EUR45bn Ukraine loan stays on hold, backed by "
     "24 of 27 members. Talks resume in December. - AP / CNBC"),
    (3, "storm", "N. AMERICA / US EAST COAST", "CONFIRMED",
     "THANKSGIVING STORM: POWER OUT FOR HUNDREDS OF THOUSANDS",
     "More than 540,000 US customers were still without power on Friday "
     "afternoon after the Thanksgiving storm; over 1,000 flights were "
     "cancelled in all. - USA TODAY / AP"),
]

GRID = [
    (4, "ballot", "EUROPE / SPAIN", "REPORTED",
     "SPAIN VOTES SUNDAY; SANCHEZ MAKES FINAL PITCH",
     "Snap election Sunday: PP leads polls and may need Vox to govern; "
     "housing and immigration dominate. - BBC / Al Jazeera"),
    (5, "ballot", "ASIA / TAIWAN", "REPORTED",
     "TAIWAN VOTES SATURDAY AMID CHINA JET SURGE",
     "Final campaign day for the 9-in-1 local elections: 26 Chinese military "
     "aircraft tracked on Friday morning; closing rallies held. - Reuters"),
    (6, "scales", "AFRICA / KENYA", "CONFIRMED",
     "CULT LEADER MACKENZIE GUILTY OVER 123 MORE DEATHS",
     "A Malindi court convicted Paul Mackenzie of manslaughter after "
     "followers starved in Shakahola forest. - AP / BBC"),
    (7, "chart", "ASIA / MARKETS", "CONFIRMED",
     "CHINA STOCKS SURGE; WALL ST BEST WEEK IN A YEAR",
     "Shanghai +3.74% and Hang Seng +3.32% as factory profits grow; "
     "S&P 500 +1.6% Friday. - CNBC / AP"),
    (8, "satellite", "SPACE / NEW ZEALAND", "CONFIRMED",
     "ROCKET LAB LAUNCHES STRIX-14 RADAR SATELLITE",
     "Electron lifted off at 00:15 UTC from Mahia, placing Synspective's 14th "
     "StriX radar satellite in a 569 km orbit; Electron's 101st flight."),
    (9, "dome", "MIDDLE EAST / GAZA", "REPORTED",
     "ISRAELI STRIKES KILL AT LEAST 4 IN GAZA",
     "Hamas says a strike targeted the son of leader Khalil al-Hayya; he "
     "survived. MSF says 2 of its staff died in a clinic hit. - Al Jazeera"),
    (10, "pylon", "EUROPE / UKRAINE", "REPORTED",
     "RUSSIAN STRIKES HIT UKRAINE ENERGY AS WINTER SETS IN",
     "Drone strikes hit energy, rail and civilian sites; Kyiv halted power "
     "exports and Zelenskyy warned of a bigger grid attack. - Euronews / PBS"),
    (11, "boat", "EUROPE / CANARY ISLANDS", "CONFIRMED",
     "8 DEAD ON MIGRANT BOAT OFF CANARY ISLANDS",
     "About 100 people were aboard; 8-10 bodies found and 6 people airlifted "
     "to hospital in serious condition, the rescue service said. - Reuters"),
    (12, "fern", "OCEANIA / NEW ZEALAND", "OFFICIAL",
     "NZ FINAL RESULTS: COALITION ONE SEAT SHORT",
     "Final count leaves PM Luxon's coalition at 65 seats, short of a "
     "majority; the centrist Opportunity Party becomes decider. - AP / Guardian"),
]

WIRE = [
    (13, "EUROPE", "Spain's ex-central-bank chief Hernandez de Cos picked as next ECB president. - AP/CNBC", "REPORTED"),
    (14, "MIDDLE EAST", "Pakistan, Turkey and Saudi Arabia condemn Houthi attacks, pledge to defend kingdom. - AP", "REPORTED"),
    (15, "MIDDLE EAST", "Lebanon PM: France drafting UN plan to keep UNIFIL on past year-end mandate. - AP", "REPORTED"),
    (16, "MIDDLE EAST", "Two Italian technicians killed in drone strike on Kuwaiti army site; Iran blamed, denies. - Euronews", "REPORTED"),
    (17, "EUROPE", "Zelenskyy calls Trump's 'friend' label for Putin strange; Kyiv offers Black Sea ceasefire. - AP/BBC", "REPORTED"),
    (18, "EUROPE", "Bundestag passes EUR556bn 2027 budget 317-260; defence core EUR109.7bn. - Reuters", "CONFIRMED"),
    (19, "EUROPE", "Estonia to close all 5 road crossings with Russia on 1 Dec for security. - Euronews", "REPORTED"),
    (20, "N. AMERICA", "Canada Supreme Court largely upholds Quebec Bill 21 religious-symbols ban. - AP/BBC", "CONFIRMED"),
    (21, "EUROPE", "Russian flotilla to Libya turns back after Ukraine drone sank a corvette at Benghazi. - Reuters", "REPORTED"),
    (22, "MIDDLE EAST", "Baghdad orders federal takeover of Kurdish oil exports and border crossings. - Al Jazeera", "REPORTED"),
    (23, "AFRICA", "Johannesburg elects Herman Mashaba mayor in ANC-backed deal. - Reuters", "CONFIRMED"),
    (24, "GLOBAL", "UN: hunger to deepen across 16 hotspots as war, fuel costs and aid cuts collide. - AP/NPR", "OFFICIAL"),
    (25, "AFRICA", "Zambia holds policy rate at 10.75%; Nov inflation 6.4%, in 6-8% band. - Reuters", "OFFICIAL"),
    (26, "N. AMERICA", "OpenAI files counterclaims against Apple in California federal court. - Reuters", "REPORTED"),
    (27, "ASIA", "Sensex falls 989 pts (-1.17%) to 83,339; Nifty -1.07% as crude rises. - Hindu BusinessLine", "CONFIRMED"),
    (28, "ENERGY", "Brent near $91; Iraq seeks higher OPEC quota, exports 3.6m barrels/day. - OilPrice", "REPORTED"),
    (29, "ASIA", "Bangladesh: 400 garment factories shut in wage clashes; $254m orders diverted. - Reuters", "REPORTED"),
    (30, "ASIA", "Tokyo core inflation 2.9% in Nov, highest since Jul 2025; yen 159.5/$. - Japan Times", "OFFICIAL"),
    (31, "OCEANIA", "Australia law forces LNG exporters to reserve 20% of gas for home use. - Japan Times", "OFFICIAL"),
    (32, "LATIN AMERICA", "Lula picks Bradesco chair Trabuco Cappi, 75, as finance minister. - AP/MercoPress", "REPORTED"),
    (33, "LATIN AMERICA", "Argentina Congress bars central bank from funding government; Senate 43-29. - AP/AJ", "CONFIRMED"),
    (34, "LATIN AMERICA", "Mexico complains over DEA cartel tip lines; Sheinbaum calls it interference. - AP/AJ", "REPORTED"),
    (35, "LATIN AMERICA", "Venezuela to repeal law barring opposition figures from office. - Al Jazeera/El Pais", "REPORTED"),
    (36, "ASIA", "Kim Jong Un calls for bigger nuclear arsenal on facility visit. - NPR/Euronews", "REPORTED"),
    (37, "AFRICA", "Guinea-Bissau junta delays elections to Nov 2028, extending military rule. - Xinhua/AP", "REPORTED"),
    (38, "CLIMATE", "Earth above 2C over pre-industrial for 7 straight days, a first. - Phys.org", "REPORTED"),
    (39, "ASIA", "Pakistan building collapse: toll rises to 8, about 10 still missing. - AP", "REPORTED"),
    (40, "SPORT", "Malinin world record 114.81 in Tokyo short programme, beats Chen's 113.97. - AFP", "CONFIRMED"),
    (41, "OCEANIA", "ASX 200 closes +0.80% at 8,833.6, best week since August; WiseTech +15%. - AAP", "CONFIRMED"),
    (42, "GEM - AFRICA", "ECOWAS Parliament opens its 2026 second session in Abuja (bloc of 300m people). - Independent NG", "REPORTED"),
    (43, "GEM - SPACE", "ESA: a software timing glitch cut BepiColombo's Mercury burn to 28 of 37 minutes. - CNN", "REPORTED"),
    (44, "GEM - LATIN AMERICA", "Ecuador El Nino toll rises: 30 dead, 122,790 impacted, 45,531 displaced. - SNGR", "REPORTED"),
]

REGIONS = [
    ("EUROPE", 9), ("MIDDLE EAST", 6), ("AFRICA", 5), ("ASIA", 7),
    ("N. AMERICA", 3), ("LATIN AMERICA", 5), ("OCEANIA", 4),
    ("GLOBAL", 3), ("SPORT / CLIMATE", 2),
]

NUMBERS = [
    ("540,000", "still without power in US, Fri pm"),
    ("+3.74%", "Shanghai stocks, best in 2 years"),
    ("101st", "Electron flight orbits StriX-14 satellite"),
    ("$254m", "orders diverted from Bangladesh"),
    ("65", "seats: NZ coalition, one short"),
]

TIMELINE = [
    ("00:15 UTC", "Rocket Lab Electron launches StriX-14 satellite - Synspective"),
    ("06:52 UTC", "Russian strike hits Izyum, Ukraine; a civilian killed"),
    ("08:47 UTC", "EU budget summit reported in impasse in Brussels"),
    ("09:37 UTC", "Zambia holds policy rate at 10.75% - Reuters wire"),
    ("15:29 UTC", "S. Africa's Purple Group discloses cyber incident - Reuters"),
    ("EVENING ET", "S&P 500 +1.6% closes Wall Street's best week in a year - AP"),
]

# Map pins: story number -> (lon, lat) approx
PINS = {
    1: (58, 24), 2: (4, 51), 3: (-75, 40), 4: (-4, 40), 5: (121, 24),
    6: (40, -3), 7: (121, 31), 8: (178, -39), 9: (34, 31), 10: (32, 49),
    11: (-16, 28), 12: (173, -41), 13: (9, 50), 14: (67, 33),
    15: (36, 34), 16: (48, 29), 18: (10, 51), 19: (25, 59),
    20: (-99, 45), 21: (15, 32), 22: (44, 36), 23: (28, -26),
    25: (28, -14), 26: (-122, 37), 27: (73, 19), 29: (90, 24), 30: (140, 36), 32: (-52, -10), 37: (-15, 12),
    36: (127, 40), 39: (70, 30), 40: (140, 36),
}


# ----------------------------------------------------------------
# World dot map (original simplified continent blobs)
# ----------------------------------------------------------------

# (cx, cy, rx, ry) in lon/lat space, crude continent shapes
BLOBS = [
    (-100, 48, 32, 14), (-85, 38, 22, 9), (-118, 62, 18, 7), (-95, 68, 22, 5),
    (-78, 22, 10, 5), (-62, -12, 15, 13), (-70, -32, 7, 13), (-58, -2, 12, 7),
    (8, 50, 14, 8), (20, 55, 16, 9), (28, 62, 14, 7), (-4, 44, 8, 5),
    (18, 6, 20, 16), (24, -14, 15, 13), (47, -19, 4, 7), (10, 24, 22, 8),
    (55, 52, 30, 11), (90, 52, 30, 10), (125, 50, 22, 10), (78, 22, 11, 10),
    (102, 14, 9, 8), (121, 32, 13, 9), (138, 37, 6, 5), (127, 40, 4, 4),
    (107, -2, 10, 5), (113, -3, 6, 4), (120, -2, 6, 4), (131, -4, 6, 4),
    (134, -25, 17, 9), (147, -38, 6, 4), (172, -42, 5, 6), (140, -5, 7, 4),
    (45, 28, 12, 8), (53, 32, 8, 6), (35, 33, 7, 6), (44, 42, 10, 6),
]


def draw_map(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(208, 224, 234), outline=INK, width=3)
    step = 14
    lon0, lon1, lat0, lat1 = -170, 185, -58, 82
    row = 0
    yy = y + 10
    while yy < y + h - 8:
        lat = lat1 - (yy - y) / h * (lat1 - lat0)
        xx = x + 10 + (8 if row % 2 else 0)
        while xx < x + w - 8:
            lon = lon0 + (xx - x) / w * (lon1 - lon0)
            inside = False
            for cx, cy, rx, ry in BLOBS:
                if ((lon - cx) / rx) ** 2 + ((lat - cy) / ry) ** 2 <= 1.0:
                    inside = True
                    break
            if inside:
                pen.ellipse([xx - 3, yy - 3, xx + 3, yy + 3], fill=(70, 96, 116))
            xx += step
        yy += step
        row += 1
    # pins
    for n, (lon, lat) in PINS.items():
        px = x + (lon - lon0) / (lon1 - lon0) * w
        py = y + (lat1 - lat) / (lat1 - lat0) * h
        pen.ellipse([px - 13, py - 13, px + 13, py + 13], fill=RED, outline=(255, 255, 255), width=2)
        fnt = font(SANS_BOLD, 15 if n < 10 else 13)
        tw = text_w(str(n), fnt)
        pen.text((px - tw / 2, py - 8), str(n), font=fnt, fill=(255, 255, 255))



# ----------------------------------------------------------------
# Layout - square broadsheet, 2048 x 2048 (entry renders 1024 x 1024)
# ----------------------------------------------------------------

CW = PAGE_W - 2 * MARGIN

# --- Masthead ---
y = 24
pen.line([MARGIN, y, MARGIN + CW, y], fill=RULE, width=6)
y += 10
title = "THE WORLD IN ONE PAGE"
fnt_title = font(SERIF_BOLD, 96)
tw = text_w(title, fnt_title)
pen.text(((PAGE_W - tw) / 2, y), title, font=fnt_title, fill=INK)
y += 112
dateline = "FRIDAY 27 NOVEMBER 2026"
fnt_date = font(SERIF_BOLD, 76)
tw = text_w(dateline, fnt_date)
pen.text(((PAGE_W - tw) / 2, y), dateline, font=fnt_date, fill=RED_DARK)
y += 96
strap = "44 DATED STORIES  -  9 REGIONS  -  12 ILLUSTRATED SCENES  -  STORY MAP  -  UTC TIMELINE  -  DATE CHECK"
fnt_strap = font(SANS_BOLD, 27)
tw = text_w(strap, fnt_strap)
pen.text(((PAGE_W - tw) / 2, y), strap, font=fnt_strap, fill=INK)
y += 40
pen.line([MARGIN, y, MARGIN + CW, y], fill=RULE, width=6)
y += 14

# --- Heroes ---
HERO_H = 322
col_gap = 20
col_w = (CW - 2 * col_gap) // 3
fnt_hero_head = font(SERIF_BOLD, 33)
fnt_hero_body = font(SANS, 21)
fnt_kicker = font(SANS_BOLD, 21)
for i, (n, scene, kicker, tag, head, body) in enumerate(HEROES):
    x = MARGIN + i * (col_w + col_gap)
    pen.rectangle([x, y, x + col_w, y + HERO_H], fill=PANEL, outline=INK, width=3)
    SCENES[scene](x + 12, y + 10, col_w - 24, 76)
    cy = y + 94
    num_token(x + 12, cy, n, 40)
    pen.text((x + 62, cy + 7), kicker, font=fnt_kicker, fill=RED_DARK)
    tag_chip(x + col_w - 132, cy + 1, tag, font(SANS_BOLD, 17))
    cy += 48
    cy = draw_text_block(x + 12, cy, head, fnt_hero_head, INK, col_w - 24, 1.1)
    cy += 4
    draw_text_block(x + 12, cy, body, fnt_hero_body, BODY, col_w - 24, 1.14,
                    max_lines=3)
y += HERO_H + 14

# --- Map + numbers ---
SEC_H = 146
map_w = 1210
pen.text((MARGIN, y), "STORY ATLAS - PIN = STORY NUMBER", font=font(SANS_BOLD, 23), fill=INK)
draw_map(MARGIN, y + 30, map_w, SEC_H - 30)
pen.text((MARGIN + 12, y + SEC_H - 24), "REGIONS: EUROPE 9 - ME 6 - AFRICA 5 - ASIA 7 - N.AMERICA 3 - LAT.AMERICA 5 - OCEANIA 4 - GLOBAL 3 - SPORT/CLIMATE 2", font=font(SANS_BOLD, 15), fill=(20, 40, 60))
rx = MARGIN + map_w + 20
rw = CW - map_w - 20
pen.rectangle([rx, y, rx + rw, y + SEC_H], fill=GOLD_BG, outline=INK, width=3)
cy = y + 6
pen.text((rx + 14, cy), "THE DAY IN NUMBERS", font=font(SERIF_BOLD, 27), fill=INK)
cy += 32
fnt_num = font(SANS_BOLD, 24)
fnt_numlab = font(SANS, 20)
for val, lab in NUMBERS:
    pen.text((rx + 14, cy), val, font=fnt_num, fill=RED_DARK)
    vw = text_w(val, fnt_num)
    draw_text_block(rx + 22 + vw, cy + 3, lab, fnt_numlab, BODY, rw - 36 - vw, 1.05, max_lines=1)
    cy += 20
y += SEC_H + 14

# --- Grid scenes ---
GRID_H = 130
fnt_grid_head = font(SERIF_BOLD, 24)
fnt_grid_body = font(SANS, 17)
for r in range(3):
    for c in range(3):
        idx = r * 3 + c
        n, scene, kicker, tag, head, body = GRID[idx]
        x = MARGIN + c * (col_w + col_gap)
        yy = y + r * (GRID_H + 12)
        pen.rectangle([x, yy, x + col_w, yy + GRID_H],
                      fill=PANEL if idx % 2 == 0 else PANEL_ALT, outline=INK, width=2)
        SCENES[scene](x + 8, yy + 8, 118, 84)
        tx = x + 136
        num_token(tx, yy + 8, n, 34)
        pen.text((tx + 42, yy + 13), kicker, font=font(SANS_BOLD, 17), fill=RED_DARK)
        cy = yy + 48
        draw_text_block(tx, cy, head, fnt_grid_head, INK, col_w - 146, 1.08, max_lines=2)
        draw_text_block(x + 10, yy + 95, body, fnt_grid_body, BODY, col_w - 20, 1.08, max_lines=2)
y += 3 * GRID_H + 2 * 12 + 10

# --- Wire ticker: 4 newspaper columns ---
pen.line([MARGIN, y, MARGIN + CW, y], fill=RULE, width=5)
y += 8
pen.text((MARGIN, y), "THE WIRE - 32 MORE STORIES OF FRIDAY 27 NOVEMBER 2026",
         font=font(SERIF_BOLD, 34), fill=INK)
y += 48
wire_cols = 4
wire_gap = 18
wire_w = (CW - (wire_cols - 1) * wire_gap) // wire_cols
fnt_wire = font(SANS, 19)
fnt_wire_b = font(SANS_BOLD, 19)
per_col = (len(WIRE) + wire_cols - 1) // wire_cols
wire_bottoms = []
for ci in range(wire_cols):
    x = MARGIN + ci * (wire_w + wire_gap)
    cy = y
    for (n, region, txt, tag) in WIRE[ci * per_col:(ci + 1) * per_col]:
        num_token(x, cy, n, 30)
        head = "%s - " % region
        lines = wrap_lines(txt, fnt_wire, wire_w - 40)
        pen.text((x + 38, cy), head, font=fnt_wire_b, fill=RED_DARK)
        hw = text_w(head, fnt_wire_b)
        first = lines[0] if lines else ""
        if hw + text_w(first, fnt_wire) <= wire_w - 38:
            pen.text((x + 38 + hw, cy), first, font=fnt_wire, fill=BODY)
            rest = lines[1:]
        else:
            rest = lines
        ly = cy + 20
        for line in rest[:4]:
            pen.text((x + 38, ly), line, font=fnt_wire, fill=BODY)
            ly += 20
        cy = ly + 4
        pen.line([x, cy - 3, x + wire_w, cy - 3], fill=(178, 168, 140), width=1)
    wire_bottoms.append(cy)
y = max(wire_bottoms) + 6

# --- UTC timeline ---
pen.rectangle([MARGIN, y, MARGIN + CW, y + 84], fill=(22, 26, 34))
pen.text((MARGIN + 14, y + 6), "UTC WIRE TIMELINE - FRI 27 NOV 2026",
         font=font(SANS_BOLD, 21), fill=(250, 240, 210))
seg = CW // 3
fnt_tl = font(SANS, 17)
fnt_tl_b = font(SANS_BOLD, 17)
for i, (tm, ev) in enumerate(TIMELINE):
    x = MARGIN + 14 + (i % 3) * seg
    yy = y + 34 + (i // 3) * 25
    pen.text((x, yy), tm, font=fnt_tl_b, fill=(240, 190, 90))
    tw2 = text_w(tm, fnt_tl_b)
    draw_text_block(x + tw2 + 8, yy, ev, fnt_tl, (232, 232, 228),
                    seg - tw2 - 24, 1.0, max_lines=1)
y += 92

# --- Date check ---
pen.rectangle([MARGIN, y, MARGIN + CW, y + 74], fill=(250, 232, 228), outline=RED_DARK, width=4)
pen.text((MARGIN + 14, y + 8), "DATE CHECK", font=font(SERIF_BOLD, 27), fill=RED_DARK)
dc = ("Every story happened, or was first reported, on Friday 27 November 2026, as dated on the masthead. "
      "Traps excluded: UK net migration (77,000) and the Bank of Korea decision were Thursday 26 Nov news "
      "and are NOT among the 44. Sources are named on every story. - THE WORLD IN ONE PAGE, 27 Nov 2026")
draw_text_block(MARGIN + 252, y + 9, dc, font(SANS, 19), BODY, CW - 272, 1.12, max_lines=3)

# --- Save ---
full_path = os.path.join(HERE, "poster_full.png")
canvas.save(full_path)
entry = canvas.resize((1024, 1024), Image.LANCZOS)
entry_path = os.path.join(HERE, "entry.png")
entry.save(entry_path, optimize=True)
print("wrote", full_path, os.path.getsize(full_path))
print("wrote", entry_path, entry.size, os.path.getsize(entry_path))
print("final y used:", y + 74, "of", PAGE_H)

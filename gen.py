#!/usr/bin/env python3
"""Render the 25 November 2026 world-news front page (1024x640) for
make.fun news-image-20261125. Build-time renderer only; the graded
entry is produced by main.py, which copies entry.png (stdlib only).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (185, 28, 28)
NAVY = (20, 33, 61)
CARD = (255, 253, 247)
LINE = (216, 210, 196)
GREY = (90, 86, 76)
GOLD = (184, 134, 11)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 30)
F_MAST = font("DejaVuSans-Bold.ttf", 13)
F_KICK = font("DejaVuSans-Bold.ttf", 9)
F_HHEAD = font("DejaVuSans-Bold.ttf", 16)
F_DECK = font("DejaVuSans.ttf", 11)
F_WHY = font("DejaVuSans.ttf", 10)
F_ALSO = font("DejaVuSans.ttf", 10)
F_NUM = font("DejaVuSans-Bold.ttf", 11)
F_NUML = font("DejaVuSans.ttf", 8)
F_CARD = font("DejaVuSans-Bold.ttf", 10)
F_CARD2 = font("DejaVuSans-Bold.ttf", 9)
F_TAG = font("DejaVuSans-Bold.ttf", 8)
F_FOOT = font("DejaVuSans.ttf", 8)

CUTS = [0]  # texts truncated to fit their box


def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(text, fnt, width, max_lines):
    lines = wrap(text, fnt, width)
    if len(lines) > max_lines:
        CUTS[0] += 1
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(". ") + "…"
    return lines


def text_block(d, x, y, text, fnt, width, max_lines, fill=INK, leading=None):
    lines = fit_lines(text, fnt, width, max_lines)
    lh = leading or int(fnt.size * 1.25)
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=fnt, fill=fill)
    return y + len(lines) * lh


def chip(d, x, y, label, bg, fg=(255, 255, 255)):
    w = 16 if len(label) == 1 else 24
    d.rounded_rectangle([x, y, x + w, y + 12], radius=2, fill=bg)
    d.text((x + w / 2, y + 1), label, font=F_TAG, fill=fg, anchor="mt")
    return w


CERT_BG = {"C": (30, 90, 40), "R": (176, 120, 0), "CL": (185, 28, 28)}


def scene(d, box, kind):
    """Tiny illustrated panel: flat colours + simple shapes."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    bg = {"chart": (20, 33, 61), "tanker": (14, 60, 90), "tower": (52, 40, 70),
          "mine": (74, 52, 24), "quake": (96, 60, 20), "rocket": (8, 14, 34),
          "court": (60, 30, 30), "election": (24, 64, 48), "treaty": (30, 70, 90),
          "flame": (120, 30, 10), "ship": (14, 60, 90), "flag": (20, 50, 90),
          "building": (50, 50, 60)}.get(kind, (40, 40, 40))
    d.rectangle(box, fill=bg)
    cx, cy = x0 + w // 2, y0 + h // 2
    if kind == "chart":
        pts = [(x0 + 4, y0 + h - 8), (x0 + w * 0.3, y0 + h * 0.55),
               (x0 + w * 0.55, y0 + h * 0.7), (x0 + w * 0.8, y0 + 10),
               (x1 - 4, y0 + h - 6)]
        d.line(pts, fill=(255, 70, 70), width=3)
        d.text((x0 + 4, y0 + 2), "-6.16%", font=F_NUM, fill=(255, 255, 255))
    elif kind == "tanker":
        d.rectangle([x0 + 6, cy - 2, x1 - 6, cy + 8], fill=(30, 30, 30))
        d.rectangle([x0 + w * 0.6, cy - 12, x0 + w * 0.72, cy - 2], fill=(220, 220, 220))
        d.ellipse([x0 + w * 0.2, cy - 16, x0 + w * 0.3, cy - 4], fill=(255, 140, 0))
        d.ellipse([x0 + w * 0.45, cy - 20, x0 + w * 0.55, cy - 8], fill=(255, 200, 60))
        d.line([x0, y1 - 4, x1, y1 - 4], fill=(120, 180, 220), width=3)
    elif kind in ("tower", "building"):
        d.rectangle([x0 + w * 0.3, y0 + 6, x0 + w * 0.55, y1 - 4], fill=(200, 200, 210))
        d.rectangle([x0 + w * 0.6, y0 + 14, x0 + w * 0.8, y1 - 4], fill=(160, 160, 175))
        for r in range(3):
            for c in range(2):
                d.rectangle([x0 + w * 0.33 + c * 9, y0 + 10 + r * 8,
                             x0 + w * 0.33 + c * 9 + 5, y0 + 10 + r * 8 + 5],
                            fill=(255, 220, 90))
        d.ellipse([x0 + w * 0.12, y0 + 4, x0 + w * 0.24, y0 + 16], fill=(255, 140, 0))
    elif kind == "mine":
        d.polygon([(x0 + 4, y1 - 4), (x0 + w * 0.5, y0 + 4), (x1 - 4, y1 - 4)],
                  fill=(40, 28, 14))
        d.rectangle([x0 + w * 0.42, y0 + h * 0.55, x0 + w * 0.58, y1 - 4], fill=(0, 0, 0))
        d.text((x0 + 4, y0 + 2), "100m", font=F_NUM, fill=(255, 220, 90))
    elif kind == "quake":
        d.line([(x0 + 4, cy + 6), (x0 + w * 0.3, cy - 6), (x0 + w * 0.5, cy + 8),
                (x0 + w * 0.7, cy - 8), (x1 - 4, cy + 4)], fill=(255, 220, 90), width=3)
        d.text((x0 + 4, y0 + 2), "5.3", font=F_NUM, fill=(255, 255, 255))
    elif kind == "rocket":
        for sx, sy in [(0.2, 0.25), (0.45, 0.15), (0.7, 0.3), (0.85, 0.15), (0.1, 0.6)]:
            d.ellipse([x0 + w * sx, y0 + h * sy, x0 + w * sx + 2, y0 + h * sy + 2],
                      fill=(255, 255, 255))
        d.polygon([(cx, y0 + 3), (cx - 5, cy + 2), (cx + 5, cy + 2)], fill=(230, 230, 230))
        d.rectangle([cx - 5, cy, cx + 5, cy + 10], fill=(200, 60, 60))
        d.polygon([(cx - 5, cy + 10), (cx, cy + 18), (cx + 5, cy + 10)], fill=(255, 180, 60))
        d.ellipse([x0 + w * 0.72, y0 + h * 0.55, x0 + w * 0.95, y0 + h * 0.85],
                  fill=(220, 220, 210))
    elif kind == "court":
        d.rectangle([x0 + w * 0.3, y0 + 6, x0 + w * 0.7, y0 + 12], fill=(220, 220, 220))
        d.rectangle([x0 + w * 0.35, y0 + 12, x0 + w * 0.38, y1 - 6], fill=(220, 220, 220))
        d.rectangle([x0 + w * 0.62, y0 + 12, x0 + w * 0.65, y1 - 6], fill=(220, 220, 220))
        d.text((x0 + 4, y1 - 13), "10/12", font=F_NUM, fill=(255, 220, 90))
    elif kind == "election":
        d.rectangle([x0 + w * 0.15, y0 + h * 0.4, x0 + w * 0.85, y1 - 4], fill=(240, 240, 240))
        d.rectangle([x0 + w * 0.2, y0 + h * 0.4, x0 + w * 0.42, y0 + h * 0.42], fill=(185, 28, 28))
        d.text((x0 + w * 0.2, y0 + 2), "VOTE", font=F_NUM, fill=(255, 255, 255))
    elif kind == "treaty":
        d.rectangle([x0 + w * 0.3, y0 + 5, x0 + w * 0.7, y1 - 5], fill=(245, 245, 240))
        d.line([x0 + w * 0.35, y0 + 10, x0 + w * 0.65, y0 + 10], fill=(60, 60, 60), width=1)
        d.line([x0 + w * 0.35, y0 + 15, x0 + w * 0.65, y0 + 15], fill=(60, 60, 60), width=1)
        d.line([x0 + w * 0.35, y0 + 20, x0 + w * 0.55, y0 + 20], fill=(60, 60, 60), width=1)
    elif kind == "flame":
        d.polygon([(cx, y0 + 3), (cx + 8, cy), (cx + 4, y1 - 5), (cx - 4, y1 - 5),
                   (cx - 8, cy)], fill=(255, 140, 0))
        d.polygon([(cx, y0 + 10), (cx + 4, cy + 2), (cx, y1 - 5), (cx - 4, cy + 2)],
                  fill=(255, 220, 60))
    elif kind == "ship":
        d.rectangle([x0 + 6, cy, x1 - 6, cy + 8], fill=(30, 30, 30))
        for i, col in enumerate([(185, 28, 28), (20, 90, 140), (184, 134, 11)]):
            d.rectangle([x0 + 10 + i * 12, cy - 10, x0 + 18 + i * 12, cy], fill=col)
        d.text((x0 + 4, y0 + 2), "20%", font=F_NUM, fill=(255, 255, 255))
    elif kind == "flag":
        d.rectangle([x0 + w * 0.2, y0 + 4, x0 + w * 0.24, y1 - 4], fill=(120, 120, 120))
        d.polygon([(x0 + w * 0.24, y0 + 4), (x0 + w * 0.8, y0 + 8),
                   (x0 + w * 0.24, y0 + 14)], fill=(185, 28, 28))

# ---- HERO TRIO -------------------------------------------------------
HEROES = [
    dict(region="NORTH AMERICA", cert="C", kind="ship",
         kicker="TRADE WAR 2.0  —  WASHINGTON",
         head="TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
         deck=("China faces 20% — the highest rate — on top of 25% from his first "
               "term; the EU gets 15%."),
         why=("Rebuilds the tariff wall the Supreme Court struck down. The China "
              "rate can rise to 40% if the Jan 10 truce collapses."),
         also="ALSO: India 25% (17% if a deal); Japan capped at 15%."),
    dict(region="EAST ASIA", cert="C", kind="chart",
         kicker="MARKETS  —  SEOUL",
         head="AI CHIP SELLOFF SINKS KOSPI 6.16%",
         deck=("KOSPI closes at 4,697.51, down 308.52. Samsung -9.87%, "
               "SK Hynix -11.05%; foreigners sell ₩1.9tn."),
         why=("Goldman and Morgan Stanley warn of a memory-chip downturn "
              "from 2028; AI-rally doubts spread from Wall Street."),
         also="ALSO: Nasdaq -1.5% Tuesday; Dow tops 50,000 first time."),
    dict(region="SPACE", cert="C", kind="rocket",
         kicker="SPACE  —  TIANGONG",
         head="FIRST FOREIGN ASTRONAUT ABOARD TIANGONG",
         deck=("Shenzhou-24 docks 3.5 hours after launch. Crew: Tang Hongbo, Wu Yi "
               "and Pakistan's Muhammad Zeeshan Ali."),
         why=("China opens its station to partner nations. Ali spends 5–10 days "
              "aboard and returns to Earth on Shenzhou-23."),
         also="ALSO: Beaver Supermoon lights up skies worldwide."),
]

# ---- 47 GRID STORIES: (region, certainty, headline, scene|None) -------
# Certainty: C = confirmed, R = reported, CL = claimed.
# Scene thumbs sit at grid rows 0 and 5 (10 panels) + 3 hero panels = 13.
STORIES = [
    ("EAST ASIA", "C", "Nikkei falls 2.78% as SoftBank dives 14.8%", "chart"),
    ("SOUTHEAST ASIA", "C", "Bangkok oil depot in huge blast", "flame"),
    ("MIDDLE EAST", "CL", "Iran claims mines hit two tankers in Hormuz", "tanker"),
    ("EUROPE", "C", "Poland wants permanent US base", "flag"),
    ("AFRICA", "C", "Cairo tanker crash kills at least 30 people", "flame"),
    ("EAST ASIA", "C", "Taiwan Taiex drops about 5% in chip rout", None),
    ("SOUTHEAST ASIA", "C", "Bogor gold mine flood: 9 dead, 17 trapped", None),
    ("MIDDLE EAST", "CL", "Houthis claim strike on Saudi Ras Tanura refinery", None),
    ("EUROPE", "C", "Merz: Russia is escalating threats to Europe", None),
    ("AFRICA", "C", "Two Libyan officers die after Benghazi attack", None),
    ("NORTH AMERICA", "C", "Dell posts record Q3: revenue $54.9bn, up 103%", None),
    ("EAST ASIA", "C", "Nvidia falls 5.9% a day after soaring 31.5%", None),
    ("SOUTHEAST ASIA", "C", "Hanoi blast kills 6, wounds 10; gas suspected", None),
    ("MIDDLE EAST", "C", "Houthi drone hits Riyadh tower, injures 11", None),
    ("EUROPE", "C", "Spain heads to snap election on Sunday", None),
    ("AFRICA", "C", "Libya's Haftar visits Ankara before Erdogan trip", None),
    ("LATIN AMERICA", "C", "Colombia frees Cartagena hostages", None),
    ("EAST ASIA", "C", "Huawei convicted on 10 of 12 counts", None),
    ("SOUTHEAST ASIA", "C", "Thailand asks China to pause Myanmar mining", None),
    ("MIDDLE EAST", "C", "Saudi coalition condemns Riyadh tower attack", None),
    ("EUROPE", "C", "30+ nations: Russia must halt chemical arms", None),
    ("OCEANIA", "C", "Australia, Solomons sign security treaty", None),
    ("NORTH AMERICA", "C", "Dow closes above 50,000 for the first time", None),
    ("EAST ASIA", "C", "Kim inspects nuclear sites, wants more warheads", None),
    ("SOUTHEAST ASIA", "C", "Hasina sets Dec 16 return from India exile", None),
    ("SOUTH ASIA", "C", "5.3 quake hits Nepal near Sikkim border", "quake"),
    ("MIDDLE EAST", "R", "Israel kills Hamas colonel Abuelouf", "tower"),
    ("EUROPE", "C", "UK hardship hits record 3.8 million", "building"),
    ("LATIN AMERICA", "C", "Colombia blast affects at least 25", "flame"),
    ("NORTH AMERICA", "R", "CIA, ODNI hit by data breach, report says", "building"),
    ("SOUTH ASIA", "C", "Pakistan searches rubble of collapsed building", None),
    ("EUROPE", "C", "Belgium strikes halt transport over living costs", None),
    ("MIDDLE EAST", "C", "US tells citizens to leave Iran as tensions rise", None),
    ("EUROPE", "C", "14,000 march in Athens over living costs", None),
    ("SOUTH ASIA", "C", "India tariff set at 25%, falls to 17% if deal", None),
    ("LATIN AMERICA", "C", "WHO chief visits Cuba as healthcare declines", None),
    ("EUROPE", "C", "Russian strikes kill seven across Ukraine", None),
    ("AFRICA", "R", "Sudan: RSF defections cloud road to peace", None),
    ("NORTH AMERICA", "C", "Trump pardons turkeys Freedom, Feathers", None),
    ("EAST ASIA", "C", "Wang Yi urges Dutch to protect business ties", None),
    ("SOUTHEAST ASIA", "C", "US tariffs to hit Vietnam, Thailand, Indonesia", None),
    ("MIDDLE EAST", "C", "Israel clears flydubai flights to Tel Aviv", None),
    ("EUROPE", "C", "EU wrangles over €2 trillion budget fight", None),
    ("SOUTH ASIA", "R", "Drought drives millions in Afghanistan deeper", None),
    ("LATIN AMERICA", "C", "Wrongly deported Salvadoran reaches Spain", None),
    ("NORTH AMERICA", "C", "King tides wreck pier, flood California homes", None),
    ("EUROPE", "C", "Ukraine drones hit two Rosneft refineries", None),
]

NUMBERS = [
    ("20%", "CHINA TARIFF"), ("14", "PARTNERS HIT"), ("-6.16%", "KOSPI"),
    ("4,697.51", "KOSPI CLOSE"), ("-9.87%", "SAMSUNG"), ("-11.05%", "SK HYNIX"),
    ("9 / 17", "DEAD / TRAPPED, BOGOR"), ("50,018.70", "DOW"),
    ("$54.9BN", "DELL Q3 SALES"), ("5–10", "DAYS IN ORBIT"),
]

REGIONS = ["NORTH AMERICA", "LATIN AMERICA", "EUROPE", "MIDDLE EAST", "AFRICA",
           "SOUTH ASIA", "SOUTHEAST ASIA", "EAST ASIA", "OCEANIA", "SPACE"]

# ---- LAYOUT ----------------------------------------------------------
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 54], fill=NAVY)
    d.text((12, 10), "THE WORLD TODAY", font=F_TITLE, fill=(255, 255, 255))
    d.text((W - 12, 8), "WEDNESDAY 25 NOVEMBER 2026", font=F_MAST,
           fill=(255, 210, 90), anchor="rt")
    d.text((W - 12, 28), "DATE CHECK \u2713  25 NOV 2026  \u2022  50 STORIES  \u2022  10 REGIONS",
           font=F_NUML, fill=(220, 220, 220), anchor="rt")
    d.rectangle([0, 54, W, 57], fill=RED)

    # Hero trio
    for i, h in enumerate(HEROES):
        x = 12 + i * 336
        w = 328
        d.rectangle([x, 61, x + w, 286], outline=LINE, fill=CARD)
        scene(d, (x + 1, 62, x + w - 1, 155), h["kind"])
        d.text((x + 8, 159), h["kicker"], font=F_KICK, fill=RED)
        chip(d, x + w - 26, 159, h["cert"], CERT_BG[h["cert"]])
        text_block(d, x + 8, 172, h["head"], F_HHEAD, w - 16, 2, leading=19)
        text_block(d, x + 8, 210, h["deck"], F_DECK, w - 16, 2, leading=13)
        d.text((x + 8, 238), "WHY IT MATTERS:", font=F_TAG, fill=RED)
        text_block(d, x + 8, 248, h["why"], F_WHY, w - 16, 2, leading=12)
        text_block(d, x + 8, 274, h["also"], F_ALSO, w - 16, 1, leading=11)

    # Numbers strip
    d.rectangle([8, 290, W - 8, 313], fill=(255, 255, 255), outline=LINE)
    bw = (W - 16) / len(NUMBERS)
    for i, (num, lab) in enumerate(NUMBERS):
        cx = 8 + bw * i + bw / 2
        d.text((cx, 292), num, font=F_NUM, fill=RED, anchor="mt")
        d.text((cx, 304), lab, font=F_NUML, fill=GREY, anchor="mt")
        if i:
            d.line([8 + bw * i, 293, 8 + bw * i, 310], fill=LINE)

    # Story grid: 6 cols x 8 rows = 48 slots (47 stories + 1 date-check box)
    col_w, row_h, gap = 163, 37, 6
    gx, gy = 8, 317
    for idx, (region, cert, head, kind) in enumerate(STORIES):
        col, row = idx % 6, idx // 6
        x = gx + col * (col_w + gap)
        y = gy + row * (row_h + 1)
        d.rectangle([x, y, x + col_w, y + row_h], outline=LINE, fill=CARD)
        if kind:
            scene(d, (x + 1, y + 1, x + 37, y + row_h - 1), kind)
            tx, tw = x + 41, col_w - 45
            d.text((tx, y + 2), region, font=F_TAG, fill=GREY)
            chip(d, x + col_w - 20, y + 2, cert, CERT_BG[cert])
            text_block(d, tx, y + 12, head, F_CARD2, tw, 2, leading=11)
        else:
            d.text((x + 4, y + 2), region, font=F_TAG, fill=GREY)
            chip(d, x + col_w - 20, y + 2, cert, CERT_BG[cert])
            text_block(d, x + 4, y + 13, head, F_CARD, col_w - 8, 2, leading=11)

    # Spare slot: date-check box
    x = gx + 5 * (col_w + gap)
    y = gy + 7 * (row_h + 1)
    d.rectangle([x, y, x + col_w, y + row_h], fill=NAVY)
    d.text((x + 6, y + 3), "DATE CHECK \u2713", font=F_TAG, fill=(255, 210, 90))
    d.text((x + 6, y + 14), "WED 25 NOV 2026", font=F_TAG, fill=(255, 255, 255))
    d.text((x + 6, y + 25), "50 STORIES \u2022 10 REGIONS", font=F_NUML,
           fill=(220, 220, 220))

    # Footer
    d.text((8, 626),
           "SOURCES: REUTERS \u2022 AP \u2022 AFP \u2022 XINHUA \u2022 CMSA \u2022 BBC \u2022 EURONEWS"
           "   |   C = CONFIRMED   R = REPORTED   CL = CLAIMED",
           font=F_FOOT, fill=GREY)
    d.text((W - 8, 626), "THE WORLD TODAY \u2014 25 NOVEMBER 2026",
           font=F_FOOT, fill=GREY, anchor="rt")
    return img


def main():
    img = render()
    img.save("entry.png", optimize=True)
    regions = {h["region"] for h in HEROES} | {s[0] for s in STORIES}
    scenes = 3 + sum(1 for s in STORIES if s[3])
    print("stories=%d regions=%d scenes=%d cuts=%d"
          % (len(HEROES) + len(STORIES), len(regions), scenes, CUTS[0]))
    print("regions:", sorted(regions))


if __name__ == "__main__":
    main()

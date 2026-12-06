#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page (1024x1024)."""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (20, 32, 28)
PAPER = (247, 243, 230)
RED = (179, 39, 30)
AMBER = (240, 178, 60)
TEAL = (14, 42, 36)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, font, fill, width, leading):
    for line in wrap(d, text, font, width):
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def pill(d, x, y, label, color):
    f = F(SANS, 11)
    w = d.textlength(label, font=f) + 16
    d.rounded_rectangle([x, y, x + w, y + 19], 9, fill=color)
    d.text((x + 8, y + 3), label, font=f, fill=(255, 255, 255))
    return x + w


def num_badge(d, x, y, n, r=15):
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=3)
    f = F(SANS, 16 if n < 10 else 13)
    tw = d.textlength(str(n), font=f)
    d.text((x - tw / 2, y - 10), str(n), font=f, fill=(255, 255, 255))


def scene_kyiv(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(24, 34, 64))
    for i, bh in enumerate([70, 110, 55, 130, 80, 100, 60]):
        bx = x0 + 8 + i * 27
        d.rectangle([bx, y1 - bh, bx + 22, y1], fill=(12, 18, 38))
        for wy in range(y1 - bh + 8, y1 - 8, 14):
            d.rectangle([bx + 5, wy, bx + 9, wy + 6], fill=AMBER)
            d.rectangle([bx + 13, wy, bx + 17, wy + 6], fill=(255, 220, 140))
    for i in range(9):  # drone dots with trails
        dx, dy = x0 + 18 + i * 21, y0 + 22 + (i % 3) * 16
        d.line([dx - 12, dy + 8, dx, dy], fill=(255, 150, 90), width=2)
        d.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=(255, 190, 110))
    cx, cy = x0 + 140, y0 + 58  # blast star
    for a in range(0, 360, 30):
        r = 26 if a % 60 == 0 else 15
        d.line([cx, cy, cx + r * math.cos(math.radians(a)),
                cy + r * math.sin(math.radians(a))], fill=(255, 120, 40), width=4)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 210, 90))


def scene_gambia(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(246, 205, 120))
    d.rectangle([x0, y1 - 34, x1, y1], fill=(196, 120, 52))
    bx, by = x0 + 48, y0 + 74  # ballot box
    d.rounded_rectangle([bx, by, bx + 104, by + 74], 8, fill=(24, 96, 84))
    d.rectangle([bx + 18, by - 8, bx + 86, by + 4], fill=(14, 64, 56))
    d.ellipse([bx + 40, by + 22, bx + 64, by + 46], fill=(255, 255, 255))
    d.text((bx + 45, by + 25), "X", font=F(SANS, 18), fill=RED)
    for i, c in enumerate([(179, 39, 30), (30, 90, 160), (240, 178, 60),
                           (40, 140, 80), (120, 60, 160)]):  # marbles
        mx, my = x0 + 26 + i * 36, y0 + 34 + (i % 2) * 14
        d.ellipse([mx, my, mx + 24, my + 24], fill=c, outline=(255, 255, 255), width=2)
        d.ellipse([mx + 5, my + 4, mx + 11, my + 10], fill=(255, 255, 255))


def scene_forthood(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(206, 214, 220))
    d.polygon([(x0 + 20, y0 + 52), (x0 + 100, y0 + 18), (x0 + 180, y0 + 52)],
              fill=(90, 100, 112))
    for i in range(5):
        cx = x0 + 34 + i * 34
        d.rectangle([cx, y0 + 58, cx + 14, y1 - 26], fill=(240, 242, 244),
                    outline=(120, 130, 140))
    d.rectangle([x0 + 16, y1 - 26, x0 + 184, y1 - 12], fill=(90, 100, 112))
    cx, cy = x0 + 100, y0 + 96  # clock at 1pm
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(255, 255, 255),
              outline=INK, width=3)
    d.line([cx, cy, cx, cy - 18], fill=INK, width=3)
    d.line([cx, cy, cx + 13, cy - 8], fill=RED, width=3)


def mini_scene(d, box, kind):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    palettes = {"shield": (36, 64, 96), "jet": (70, 130, 170), "tunnel": (60, 48, 44),
                "mine": (110, 84, 58), "coin": (28, 40, 34), "pylon": (44, 52, 72),
                "dome": (150, 110, 60), "ship": (30, 90, 120), "blast": (96, 44, 36),
                "flags": (70, 110, 70)}
    d.rectangle(box, fill=palettes[kind])
    if kind == "shield":
        d.polygon([(cx, cy - 26), (cx + 20, cy - 16), (cx + 20, cy + 8),
                   (cx, cy + 28), (cx - 20, cy + 8), (cx - 20, cy - 16)],
                  fill=(240, 240, 235), outline=AMBER, width=3)
        d.line([cx - 9, cy, cx - 2, cy + 9, cx + 11, cy - 10], fill=RED, width=4)
    elif kind == "jet":
        d.polygon([(cx + 24, cy), (cx - 6, cy - 7), (cx - 18, cy - 22),
                   (cx - 12, cy - 2), (cx - 22, cy + 12), (cx - 4, cy + 7)],
                  fill=(235, 240, 245))
        d.line([cx - 24, cy + 16, cx + 6, cy + 22], fill=(180, 220, 240), width=3)
    elif kind == "tunnel":
        d.pieslice([cx - 24, cy - 26, cx + 24, cy + 30], 180, 360, fill=(20, 16, 14))
        d.rectangle([cx - 24, cy + 2, cx + 24, cy + 28], fill=(20, 16, 14))
        for dx in (-12, 0, 12):
            d.polygon([(cx + dx, cy - 16), (cx + dx - 8, cy + 14),
                       (cx + dx + 8, cy + 14)], fill=(255, 120, 40))
    elif kind == "mine":
        d.polygon([(x0 + 4, y1 - 8), (cx - 6, y0 + 16), (cx + 14, y1 - 8)],
                  fill=(150, 116, 78))
        d.polygon([(cx + 2, y1 - 8), (cx + 22, y0 + 30), (x1 - 3, y1 - 8)],
                  fill=(120, 92, 60))
        d.polygon([(cx - 14, y1 - 8), (cx - 4, cy + 8), (cx + 6, y1 - 8)],
                  fill=(30, 24, 18))
    elif kind == "coin":
        d.ellipse([cx - 20, cy - 26, cx + 20, cy + 14], fill=AMBER,
                  outline=(255, 230, 160), width=3)
        d.text((cx - 7, cy - 20), "B", font=F(SANS, 26), fill=(90, 60, 10))
        d.line([x0 + 6, cy + 30, cx - 4, cy + 20, cx + 8, cy + 26, x1 - 6, cy + 14],
               fill=(255, 110, 90), width=3)
    elif kind == "pylon":
        d.line([cx - 18, y1 - 8, cx, y0 + 12, cx + 18, y1 - 8], fill=(220, 225, 230), width=3)
        d.line([cx - 22, y0 + 24, cx + 22, y0 + 24], fill=(220, 225, 230), width=3)
        d.line([cx - 12, cy + 6, cx + 12, cy + 6], fill=(220, 225, 230), width=2)
        d.line([x0 + 4, y0 + 30, cx - 22, y0 + 24], fill=AMBER, width=2)
        d.line([cx + 22, y0 + 24, x1 - 4, y0 + 34], fill=AMBER, width=2)
    elif kind == "dome":
        d.pieslice([cx - 24, cy - 24, cx + 24, cy + 22], 180, 360, fill=(245, 235, 210))
        d.rectangle([cx - 26, cy, cx + 26, cy + 26], fill=(245, 235, 210))
        d.line([cx, cy - 24, cx, cy - 34], fill=AMBER, width=3)
        d.ellipse([cx - 4, cy - 38, cx + 4, cy - 30], fill=AMBER)
    elif kind == "ship":
        d.polygon([(x0 + 6, cy + 12), (x1 - 6, cy + 12), (x1 - 14, cy + 26),
                   (x0 + 14, cy + 26)], fill=(40, 44, 52))
        d.rectangle([cx - 16, cy - 6, cx + 16, cy + 12], fill=(200, 90, 50))
        d.polygon([(cx + 4, cy - 26), (cx - 6, cy - 6), (cx + 14, cy - 6)],
                  fill=(255, 130, 40))
        d.line([x0 + 4, cy + 32, x1 - 4, cy + 32], fill=(160, 210, 230), width=3)
    elif kind == "blast":
        for a in range(0, 360, 24):
            r = 30 if a % 48 == 0 else 18
            d.line([cx, cy, cx + r * math.cos(math.radians(a)),
                    cy + r * math.sin(math.radians(a))], fill=(255, 140, 50), width=4)
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(255, 220, 110))
    elif kind == "flags":
        for i, c in enumerate([(220, 60, 50), (245, 240, 230), (50, 140, 80)]):
            fx = x0 + 10 + i * 16
            d.line([fx, y0 + 14, fx, y1 - 10], fill=(240, 240, 240), width=3)
            d.polygon([(fx, y0 + 14), (fx + 15, y0 + 20), (fx, y0 + 27)], fill=c)


HEROES = [
    (1, "EUROPE - WAR", "Russian barrage hits Kyiv and Kaniv, killing 4",
     "WHY: 123 drones + 25 cruise missiles overnight; Ukraine faces all-day power cuts.",
     "CONFIRMED", scene_kyiv),
    (2, "WEST AFRICA - VOTE", "Gambia votes with marbles as Barrow seeks 3rd term",
     "WHY: 1.15M voters and 7 candidates - marble ballots decide Barrow's future.",
     "CONFIRMED", scene_gambia),
    (3, "USA - JUSTICE", "Fort Hood execution set for 1pm CST",
     "WHY: Hasan's firing squad would be the first US military execution since 1961.",
     "CONFIRMED - SCHEDULED", scene_forthood),
]

CARDS = [
    (4, "SAUDI ARABIA", "Missile downed over Riyadh, 3rd night", "REPORTED", "shield"),
    (5, "HORMUZ", "US F-16 down off Oman; pilot rescued", "CLAIM - CAUSE", "jet"),
    (6, "CHINA", "Fujian tunnel truck fire kills 26", "CONFIRMED", "tunnel"),
    (7, "PAKISTAN", "Reko Diq mine attack kills 5", "REPORTED", "mine"),
    (8, "MARKETS", "Bitcoin sinks below $50k", "REPORTED", "coin"),
    (9, "UKRAINE", "All-day power cuts after grid strikes", "CONFIRMED", "pylon"),
    (10, "QATAR", "Doha Forum opens amid stalemate", "REPORTED", "dome"),
    (11, "UAE", "Tankers hit, ablaze off Fujairah", "REPORTED", "ship"),
    (12, "RUSSIA", "Sarov explosion kills 5", "REPORTED", "blast"),
    (13, "LEBANON", "Qassem launches protest campaign", "REPORTED", "flags"),
]

ALSO = [
    "Gambia: 7 candidates chase Barrow's 3rd term",
    "Farasan pier hit; limited damage reported",
    "Kaniv dam hit - CLAIM; traffic closed",
    "F-16 pilot ejected, rescued by drone boat",
    "Cause disputed: friendly-fire claim vs SAM belief",
    "Reko Diq: ~24-30 hostages, incl. foreigners",
    "Reko Diq: 950+ people secured after attack",
    "Bitcoin intraday range ~$41k-45k reported",
    "Quantum + AI encryption fears weigh on crypto",
    "Doha: Araghchi faces Iran-US stalemate",
    "Waltz named White House press secretary",
    "Artex hack claim: China-linked, Beijing denies",
    "Kyiv barrage: 25 cruise missiles overnight",
    "Kyiv barrage: 123 drones launched",
    "Riyadh: missile downed for 3rd night",
    "Sarov radiation readings normal, officials say",
    "Hasan case: 2009 Fort Hood attack killed 13",
]

KPIS = [("1.15M", "Gambia voters"), ("4", "killed Kyiv/Kaniv"),
        ("123", "drones overnight"), ("26", "dead Fujian fire"),
        ("5 + ~30", "Reko dead/hostages"), ("1961", "last US mil. execution"),
        ("3rd", "night over Riyadh")]


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, 10, fill=(188, 211, 224), outline=INK, width=2)
    d.rectangle([x0, y0, x1, y0 + 28], fill=TEAL)
    d.text((x0 + 12, y0 + 6), "WHERE IT HAPPENED - pins match story numbers",
           font=F(SANS, 13), fill=(255, 255, 255))
    land = (140, 168, 128)
    polys = [
        [(596, 300), (612, 272), (648, 256), (692, 254), (716, 278),
         (700, 302), (676, 306), (668, 330), (644, 344), (626, 326),
         (604, 322)],                                                 # N America
        [(662, 356), (690, 346), (708, 368), (700, 404), (684, 436),
         (670, 404), (658, 378)],                                     # S America
        [(758, 330), (782, 310), (820, 308), (842, 330), (836, 362),
         (818, 402), (796, 410), (782, 378), (762, 356)],              # Africa
        [(778, 296), (792, 272), (824, 258), (852, 268), (848, 292),
         (822, 304), (794, 306)],                                     # Europe
        [(848, 272), (896, 250), (950, 254), (978, 282), (962, 314),
         (930, 322), (918, 352), (896, 330), (866, 338), (848, 312),
         (838, 292)],                                                 # Asia
        [(926, 386), (962, 376), (982, 394), (968, 418), (934, 414)],  # Australia
    ]
    for p in polys:
        d.polygon(p, fill=land, outline=(96, 124, 92))
    pins = [(1, 818, 282), (2, 776, 338), (3, 652, 318), (4, 840, 322),
            (5, 862, 314), (6, 922, 318), (7, 878, 300), (8, 724, 306),
            (9, 806, 296), (10, 852, 336), (11, 874, 330), (12, 836, 268),
            (13, 822, 314)]
    for n, px, py in pins:
        d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=RED,
                  outline=(255, 255, 255), width=2)
        f = F(SANS, 11)
        tw = d.textlength(str(n), font=f)
        d.text((px - tw / 2, py - 7), str(n), font=f, fill=(255, 255, 255))
    d.text((x0 + 12, y1 - 22), "8 = Bitcoin (global markets)",
           font=F(SANS_R, 12), fill=INK)


def main():
    img = Image.new("RGB", (W, H), (220, 231, 221))
    d = ImageDraw.Draw(img)
    # Masthead
    d.rectangle([0, 0, W, 116], fill=TEAL)
    d.rectangle([0, 0, 14, 116], fill=RED)
    d.text((34, 13), "THE WORLD IN ONE PAGE  -  30 STORIES  -  14 PICTURED",
           font=F(SANS, 15), fill=AMBER)
    d.text((32, 36), "Saturday 5 December 2026", font=F(SERIF, 55),
           fill=(255, 252, 240))
    # Ticker
    d.rectangle([0, 116, W, 144], fill=RED)
    d.text((20, 121), "BREAKING  Kyiv barrage kills 4  -  Gambia votes with marbles  -  "
                      "F-16 down near Hormuz  -  Bitcoin below $50k",
           font=F(SANS, 16), fill=(255, 255, 255))
    # KPI strip
    kx = 16
    for value, label in KPIS:
        d.rounded_rectangle([kx, 152, kx + 136, 204], 8, fill=PAPER,
                            outline=(150, 160, 148), width=2)
        f = F(SANS, 25)
        tw = d.textlength(value, font=f)
        d.text((kx + (136 - tw) / 2, 157), value, font=f, fill=RED)
        lf = F(SANS_R, 11.5)
        lines = wrap(d, label, lf, 128)
        ly = 188 if len(lines) == 1 else 184
        for line in lines[:2]:
            tw = d.textlength(line, font=lf)
            d.text((kx + (136 - tw) / 2, ly), line, font=lf, fill=INK)
            ly += 13
        kx += 144
    # Heroes
    hy = 212
    for n, kicker, head, why, status, scene in HEROES:
        d.rounded_rectangle([16, hy, 560, hy + 172], 10, fill=PAPER,
                            outline=(150, 160, 148), width=2)
        scene(d, (16, hy, 212, hy + 172))
        num_badge(d, 42, hy + 28, n)
        tx = 226
        d.text((tx, hy + 12), kicker, font=F(SANS, 13), fill=RED)
        pw = d.textlength(status, font=F(SANS, 11)) + 16
        pill(d, 548 - pw, hy + 9, status,
             TEAL if "CONFIRMED" in status else (150, 90, 20))
        y = text_block(d, tx, hy + 36, head, F(SERIF, 26), INK, 322, 30)
        text_block(d, tx, y + 5, why, F(SANS_R, 14.5), (52, 64, 58), 322, 19)
        hy += 182
    # Map + ALSO
    draw_map(d, (572, 212, 1008, 464))
    d.rounded_rectangle([572, 474, 1008, 748], 10, fill=(23, 53, 45))
    d.text((588, 484), "ALSO TODAY  14-30", font=F(SANS, 16), fill=AMBER)
    ay = 510
    for i, item in enumerate(ALSO):
        d.text((588, ay), str(14 + i), font=F(SANS, 13), fill=AMBER)
        d.text((620, ay), item, font=F(SANS_R, 13), fill=(244, 248, 244))
        ay += 13.8
    # Small cards 4-13
    for idx, (n, kicker, head, status, kind) in enumerate(CARDS):
        cx = 16 + (idx % 5) * 200
        cy = 758 + (idx // 5) * 100
        d.rounded_rectangle([cx, cy, cx + 192, cy + 92], 8, fill=PAPER,
                            outline=(150, 160, 148), width=2)
        mini_scene(d, (cx, cy, cx + 56, cy + 92), kind)
        num_badge(d, cx + 28, cy + 24, n, r=13)
        d.text((cx + 64, cy + 7), kicker, font=F(SANS, 10), fill=RED)
        y = text_block(d, cx + 64, cy + 21, head, F(SANS, 13.5), INK, 122, 16)
        pill(d, cx + 64, cy + 68, status, TEAL if status == "CONFIRMED" else (150, 90, 20))
    # Footer / date check
    d.rounded_rectangle([16, 958, 1008, 1014], 8, fill=PAPER,
                        outline=(150, 160, 148), width=2)
    d.text((28, 964), "DATE CHECK: Bolton 6 months, US jobs -6,000 and Tunisia 23 dead "
                      "were 4 Dec finals - kept out of today's leads.",
           font=F(SANS, 13.5), fill=INK)
    d.text((28, 988), "CLAIM = disputed  -  REPORTED = reported, not confirmed  -  "
                      "CONFIRMED = established.  Wire + aggregator consensus, 5 Dec.",
           font=F(SANS_R, 13), fill=(52, 64, 58))
    img.save("entry.png", optimize=True)
    print("entry.png", img.size)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Render entry.png: Saturday 5 December 2026 news-image edition (family C, 25 stories)."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
random.seed(547)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
COND = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"
CONDR = "/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf"
def F(p, s): return ImageFont.truetype(p, s)
INK = (24, 28, 36); PAPER = (247, 243, 233); CREAM = (252, 249, 240)
NAVY = (13, 42, 58); TEAL = (10, 92, 96); RED = (190, 32, 40); GOLD = (216, 154, 32)
GREY = (96, 102, 112); LINE = (205, 198, 180)
img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img, "RGBA")
# geometry variant switches (defaults = shipped layout)
V_MAST = os.environ.get("V_MAST", "dark"); V_KPI = os.environ.get("V_KPI", "dark")
V_ALSO = os.environ.get("V_ALSO", "light"); V_MAP = os.environ.get("V_MAP", "top")
V_TICKER = os.environ.get("V_TICKER", "red"); V_FOOT = os.environ.get("V_FOOT", "dark")
V_WIDE = os.environ.get("V_WIDE", "right"); V_RAIL = os.environ.get("V_RAIL", "left")
LX = 348 if V_RAIL == "left" else 12

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def para(x, y, s, font, width, fill=INK, lh=None, max_lines=9):
    lh = lh or int(font.size * 1.22)
    for ln in wrap(s, font, width)[:max_lines]:
        text(x, y, ln, font, fill); y += lh
    return y

def pill(x, y, s, bg):
    f = F(BOLD, 10); w = d.textlength(s, font=f) + 14
    d.rounded_rectangle([x, y, x + w, y + 17], 8, fill=bg)
    text(x + w / 2, y + 8.5, s, f, (255, 255, 255), "mm")
    return x + w

def num_badge(x, y, n, bg=RED, r=13):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=bg, outline=(255, 255, 255), width=2)
    text(x + r, y + r, str(n), F(BOLD, 14 if n < 10 else 12), (255, 255, 255), "mm")

STATUS_BG = {"CONFIRMED": (22, 128, 74), "REPORTED": (196, 116, 18),
             "CLAIM": (150, 52, 140), "SCHEDULED": (38, 92, 160)}

def scene(x, y, w, h, kind):
    """Small flat vector scene strip, distinct silhouette per story kind (clipped)."""
    global d
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    main_d, d = d, ImageDraw.Draw(layer, "RGBA")
    _scene_draw(x, y, w, h, kind)
    d = main_d
    img.paste(layer.crop((x, y, x + w, y + h)), (x, y), layer.crop((x, y, x + w, y + h)))

def _scene_draw(x, y, w, h, kind):
    skies = {"kyiv": (52, 62, 92), "gambia": (250, 196, 96), "fort": (232, 190, 130),
              "missile": (40, 48, 78), "jet": (120, 186, 220), "tunnel": (70, 60, 58),
              "mine": (196, 168, 128), "btc": (30, 34, 52), "power": (36, 40, 62),
              "doha": (150, 206, 224), "tanker": (110, 180, 214), "sarov": (226, 170, 120),
              "dam": (126, 196, 220)}
    d.rectangle([x, y, x + w, y + h], fill=skies.get(kind, (180, 200, 220)))
    gy = y + h - max(8, h // 6)
    d.rectangle([x, gy, x + w, y + h], fill=(52, 58, 66))
    cx = x + w // 2
    if kind in ("kyiv", "power"):
        for i in range(7):
            bw = w // 9; bx = x + 6 + i * (bw + 4); bh = h // 3 + (i * 37) % (h // 3)
            d.rectangle([bx, gy - bh, bx + bw, gy], fill=(28, 32, 46))
            for r in range(3):
                if (i + r) % 2 == 0:
                    d.rectangle([bx + 3, gy - bh + 5 + r * 9, bx + 7, gy - bh + 9 + r * 9],
                                fill=(255, 214, 110) if kind == "kyiv" else (90, 96, 110))
        if kind == "kyiv":
            for i in range(5):
                px, py = x + 18 + i * (w // 5), y + 10 + (i % 2) * 8
                d.line([px - 8, py, px + 8, py], fill=(255, 120, 80), width=3)
                d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 200, 90))
        else:
            d.line([cx, gy, cx - 14, y + 8], fill=(200, 205, 215), width=3)
            d.line([cx, gy, cx + 14, y + 8], fill=(200, 205, 215), width=3)
            d.line([cx - 20, y + 14, cx + 20, y + 14], fill=(200, 205, 215), width=3)
    elif kind == "gambia":
        d.ellipse([x + w - 44, y + 6, x + w - 8, y + 42], fill=(255, 226, 140))
        d.rectangle([cx - 52, gy - 26, cx + 52, gy], fill=(120, 84, 52))
        d.rectangle([cx - 52, gy - 26, cx + 52, gy - 19], fill=(90, 62, 38))
        for i, c in enumerate([(220, 60, 60), (60, 140, 220), (60, 190, 110), (240, 200, 60), (170, 90, 200)]):
            mx = cx - 44 + i * 20
            d.ellipse([mx, gy - 48, mx + 17, gy - 31], fill=c, outline=(255, 255, 255), width=2)
    elif kind == "fort":
        d.rectangle([x + 14, gy - h // 2, x + w - 14, gy], fill=(146, 104, 66))
        for i in range(6):
            bx = x + 18 + i * ((w - 36) // 6)
            d.rectangle([bx, gy - h // 2 - 10, bx + 12, gy - h // 2], fill=(146, 104, 66))
        d.polygon([(cx, y + 6), (cx + 5, y + 20), (cx + 18, y + 20), (cx + 8, y + 28),
                   (cx + 11, y + 42), (cx, y + 34), (cx - 11, y + 42), (cx - 8, y + 28),
                   (cx - 18, y + 20), (cx - 5, y + 20)], fill=(255, 255, 255))
    elif kind == "missile":
        d.arc([x + 10, y + 4, x + w - 10, y + h + 30], 200, 335, fill=(255, 190, 90), width=4)
        d.polygon([(x + w - 34, y + 16), (x + w - 12, y + 8), (x + w - 22, y + 28)], fill=(240, 240, 245))
        d.ellipse([cx - 16, y + 12, cx + 16, y + 44], fill=(255, 140, 60))
        d.ellipse([cx - 8, y + 20, cx + 8, y + 36], fill=(255, 220, 130))
        for i in range(4):
            bx = x + 12 + i * (w // 4)
            d.rectangle([bx, gy - 22 - (i % 2) * 12, bx + 22, gy], fill=(30, 34, 52))
    elif kind == "jet":
        d.rectangle([x, gy, x + w, y + h], fill=(30, 110, 160))
        d.polygon([(cx - 52, y + h // 2), (cx + 34, y + h // 2 - 16), (cx + 58, y + h // 2 - 4),
                   (cx + 20, y + h // 2 + 8), (cx - 30, y + h // 2 + 12)], fill=(235, 240, 245))
        d.polygon([(cx - 6, y + h // 2 - 8), (cx + 16, y + 10), (cx + 30, y + 12), (cx + 18, y + h // 2)],
                  fill=(190, 200, 212))
        d.ellipse([cx + 34, gy - 14, cx + 58, gy - 2], fill=(240, 150, 40))
    elif kind == "tunnel":
        d.polygon([(x + 8, gy), (cx, y + 6), (x + w - 8, gy)], fill=(96, 88, 82))
        d.pieslice([cx - 34, gy - 52, cx + 34, gy + 16], 180, 360, fill=(24, 22, 22))
        for i in range(5):
            fx = cx - 22 + i * 11
            d.polygon([(fx, gy), (fx + 6, gy - 26 - (i % 2) * 10), (fx + 12, gy)], fill=(245, 110, 40))
        d.polygon([(cx - 10, gy), (cx, gy - 34), (cx + 10, gy)], fill=(255, 205, 80))
    elif kind == "mine":
        d.polygon([(x + 6, gy), (cx - 20, y + 12), (cx + 26, gy)], fill=(150, 118, 84))
        d.polygon([(cx - 6, gy), (cx + 40, y + 20), (x + w - 6, gy)], fill=(124, 96, 66))
        d.rectangle([cx - 4, y + 26, cx + 4, gy], fill=(70, 58, 46))
        d.line([cx - 26, y + 34, cx + 26, y + 34], fill=(70, 58, 46), width=4)
    elif kind == "btc":
        pts = [(x + 10 + i * (w - 20) // 6, y + 14 + i * (h - 34) // 6) for i in range(7)]
        d.line(pts, fill=(255, 90, 90), width=4)
        d.ellipse([cx - 24, y + 8, cx + 24, y + 56], fill=(247, 147, 26), outline=(255, 220, 160), width=3)
        text(cx, y + 32, "B", F(BOLD, 34), (255, 255, 255), "mm")
    elif kind == "doha":
        for i, bh in enumerate([h - 26, h - 12, h - 34, h - 20]):
            bx = x + 14 + i * ((w - 28) // 4)
            d.rectangle([bx, gy - bh, bx + 20, gy], fill=(238, 244, 248))
            d.polygon([(bx, gy - bh), (bx + 10, gy - bh - 12), (bx + 20, gy - bh)], fill=(90, 150, 180))
    elif kind == "tanker":
        d.rectangle([x, gy - 6, x + w, y + h], fill=(28, 104, 156))
        d.polygon([(x + 16, gy - 8), (x + w - 16, gy - 8), (x + w - 34, gy + 8), (x + 34, gy + 8)],
                  fill=(52, 58, 68))
        d.rectangle([x + w - 52, gy - 34, x + w - 30, gy - 8], fill=(235, 238, 242))
        for i in range(3):
            fx = x + 34 + i * 16
            d.polygon([(fx, gy - 8), (fx + 7, gy - 34 - i * 6), (fx + 14, gy - 8)], fill=(245, 110, 40))
    elif kind == "sarov":
        d.ellipse([cx - 30, y + 6, cx + 30, y + 52], fill=(240, 150, 80))
        d.rectangle([cx - 9, y + 40, cx + 9, gy], fill=(220, 140, 90))
        d.ellipse([cx - 42, gy - 12, cx + 42, gy + 6], fill=(200, 120, 80))
    elif kind == "dam":
        d.rectangle([x, gy - 4, x + w, y + h], fill=(36, 130, 180))
        d.rectangle([x + 10, y + 16, x + w - 10, gy - 2], fill=(170, 176, 184))
        for i in range(5):
            bx = x + 22 + i * ((w - 44) // 5)
            d.line([bx, y + 16, bx, gy - 2], fill=(120, 128, 138), width=3)
        d.arc([cx - 30, gy - 26, cx + 30, gy + 22], 0, 180, fill=(255, 255, 255), width=4)
# ---- Masthead (dark teal-navy, or light variant) ----
MAST_BG = NAVY if V_MAST == "dark" else (250, 244, 224)
MAST_FG = (255, 255, 255) if V_MAST == "dark" else NAVY
MAST_SUB = (200, 218, 228) if V_MAST == "dark" else GREY
MAST_ACC = (255, 214, 130) if V_MAST == "dark" else RED
d.rectangle([0, 0, W, 94], fill=MAST_BG)
d.rectangle([0, 94, W, 98], fill=GOLD)
text(16, 14, "THE DAILY", F(COND, 17), MAST_ACC)
text(16, 36, "SIGNAL", F(COND, 17), MAST_ACC)
text(16, 62, "World edition", F(CONDR, 13), MAST_SUB)
text(W // 2 + 30, 46, "Saturday 5 December 2026", F(SERIF, 47), MAST_FG, "mm")
text(W // 2 + 30, 80, "25 stories  ·  13 pictured  ·  every number labelled", F(CONDR, 15), MAST_SUB, "mm")
pill(918, 16, "NEWS IMAGE", RED)
text(1008, 62, "5 DEC", F(COND, 20), MAST_ACC, "ra")
# ---- Ticker ----
d.rectangle([0, 98, W, 122], fill=RED if V_TICKER == "red" else TEAL)
text(14, 110, "LIVE WIRE  ▸  Kyiv barrage  ▸  Gambia votes with marbles  ▸  Fort Hood execution set  ▸  F-16 down off Oman  ▸  Bitcoin below $50k",
     F(BOLD, 13), (255, 255, 255), "lm")
# ---- KPI strip (7 numbers, exact) ----
KPIS = [("1.15M", "Gambia voters"), ("123", "drones on Kyiv"), ("25", "cruise missiles"),
        ("26", "dead, Fujian fire"), ("5 + ~30", "Reko Diq dead/hostages"),
        ("1961", "last US military execution"), ("3rd", "night over Riyadh")]
KPI_BG = (255, 251, 238) if V_KPI == "light" else (24, 30, 44)
d.rectangle([0, 122, W, 166], fill=KPI_BG)
kw = W / 7
for i, (big, small) in enumerate(KPIS):
    x = i * kw
    if i: d.line([x, 128, x, 160], fill=LINE if V_KPI == "light" else (70, 82, 104), width=1)
    big_c = (RED if i % 2 == 0 else TEAL) if V_KPI == "light" else ((255, 214, 130) if i % 2 == 0 else (140, 220, 230))
    text(x + kw / 2, 124, big, F(COND, 24), big_c, "ma")
    text(x + kw / 2, 150, small, F(CONDR, 11 if len(small) < 24 else 9.5),
         GREY if V_KPI == "light" else (190, 200, 214), "ma")
d.line([0, 166, W, 166], fill=LINE, width=2)

HEROES = [
    (1, "EUROPE · WAR", "CONFIRMED", "kyiv",
     "Russian barrage hits Kyiv and Kaniv overnight",
     "123 drones and 25 cruise missiles; 4 killed. WHY: the heaviest night yet on the capital's grid."),
    (2, "AFRICA · ELECTION", "CONFIRMED", "gambia",
     "Gambia votes as Barrow seeks a third term",
     "1.15M voters drop marbles into drums. WHY: a rare ballot tests a young democracy."),
    (3, "AMERICAS · JUSTICE", "SCHEDULED", "fort",
     "Fort Hood firing squad set for 1pm CST",
     "First US military execution since 1961, if carried out. Not yet done."),
]
CARDS = [
    (4, "MIDDLE EAST · AIR DEFENCE", "REPORTED", "missile",
     "Houthi missile downed over Riyadh, 3rd night", "Capital defences intercept again."),
    (5, "GULF · AVIATION", "CLAIM", "jet",
     "US F-16 down near Hormuz off Oman; pilot rescued", "Pilot ejected, rescued by drone boat."),
    (6, "ASIA · DISASTER", "CONFIRMED", "tunnel",
     "Fujian tunnel truck fire kills 26", "Blaze traps vehicles in the tunnel."),
    (7, "ASIA · ATTACK", "REPORTED", "mine",
     "Reko Diq mine attack: 5 killed, ~24-30 hostages", "Foreigners among the hostages."),
    (8, "MARKETS · CRYPTO", "REPORTED", "btc",
     "Bitcoin below $50k, ~$41-45k intraday range", "Quantum / AI encryption fears cited."),
    (9, "EUROPE · ENERGY", "CONFIRMED", "power",
     "Ukraine all-day power cuts after grid strikes", "Outages stretch nationwide."),
    (10, "MIDDLE EAST · DIPLOMACY", "REPORTED", "doha",
     "Doha Forum opens amid Iran-US stalemate", "Araghchi attends; talks stay frozen."),
    (11, "GULF · SHIPPING", "REPORTED", "tanker",
     "Tankers hit, on fire off Fujairah, Hormuz", "UAE coast shipping on alert."),
    (12, "EUROPE · EXPLOSION", "REPORTED", "sarov",
     "Sarov explosion kills 5; radiation normal", "No radiation rise reported."),
    (13, "EUROPE · WAR", "CLAIM", "dam",
     "Kaniv dam reported hit; traffic closed", "Claim follows the night barrage."),
]

def hero_card(x, y, w, h, story, wide=False):
    n, kick, status, kind, head, body = story
    d.rounded_rectangle([x, y, x + w, y + h], 10, fill=CREAM, outline=LINE, width=2)
    sw = int(w * 0.42) if wide else w - 16
    sh = h - 16 if wide else 50
    sx = (x + 8 if V_WIDE == "left" else x + w - sw - 8) if wide else (x + 8)
    sy = y + 8
    scene(sx, sy, sw, sh, kind)
    num_badge(sx + 6, sy + 6, n)
    tx = (x + sw + 22) if (wide and V_WIDE == "left") else x + 14
    tw = (w - sw - 34) if wide else (w - 28)
    ty = y + 12 if wide else y + sh + 16
    text(tx, ty, kick, F(BOLD, 11), TEAL); ty += 17
    ty = para(tx, ty, head, F(SERIF, 21 if wide else 17), tw, INK, lh=24 if wide else 20, max_lines=3)
    ty += 3
    ty = para(tx, ty, body, F(CONDR, 14.5 if wide else 13.5), tw, (58, 64, 74),
              lh=17 if wide else 15, max_lines=4 if wide else 2)
    pill(tx, y + h - 26, status, STATUS_BG[status])
    text(x + w - 12, y + h - 24, "wire + aggregator", F(CONDR, 11), GREY, "ra")

# Hero geometry: wide Kyiv on top, Gambia + Fort Hood below (left column)
hero_card(LX, 174, 640, 158, HEROES[0], wide=True)
hero_card(LX, 340, 316, 188, HEROES[1])
hero_card(LX + 324, 340, 316, 188, HEROES[2])

def small_card(x, y, w, h, story):
    n, kick, status, kind, head, body = story
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=CREAM, outline=LINE, width=1)
    scene(x + 6, y + 6, 76, h - 12, kind)
    num_badge(x + 10, y + 10, n, r=11)
    tx = x + 90; tw = w - 100
    text(tx, y + 5, kick, F(BOLD, 9.5), TEAL)
    ty = para(tx, y + 17, head, F(BOLD, 12.5), tw, INK, lh=13.5, max_lines=2)
    ty = para(tx, ty + 1, body, F(CONDR, 12), tw, (58, 64, 74), lh=13, max_lines=1)
    pill(tx, y + h - 22, status, STATUS_BG[status])

for i, story in enumerate(CARDS):
    col, row = i % 2, i // 2
    small_card(LX + col * 324, 536 + row * 88, 316, 84, story)
# ---- Right rail: world map with numbered pins ----
MX, MW, MH = (12 if V_RAIL == "left" else 664), 348, 172
MY = 806 if V_MAP == "bottom" else 174
d.rounded_rectangle([MX, MY, MX + MW, MY + MH], 10, fill=(214, 232, 240), outline=LINE, width=2)
text(MX + 12, MY + 8, "WHERE IT HAPPENED", F(BOLD, 12), NAVY)
text(MX + MW - 12, MY + 8, "pins = story numbers", F(CONDR, 11), GREY, "ra")
# rough continent blobs (lon/lat -> map px), dotted fill
CONTINENTS = [
    [(-168, 66), (-140, 70), (-110, 68), (-85, 66), (-70, 62), (-55, 52), (-65, 44), (-74, 39),
     (-80, 32), (-81, 26), (-90, 21), (-97, 16), (-105, 20), (-114, 30), (-122, 37), (-124, 48), (-140, 60)],
    [(-78, 7), (-62, 10), (-50, 0), (-35, -8), (-40, -20), (-52, -32), (-65, -41), (-72, -52),
     (-74, -44), (-72, -30), (-70, -18), (-77, -8)],
    [(-17, 15), (-10, 31), (10, 37), (30, 31), (43, 12), (51, 10), (40, -6), (36, -20),
     (26, -33), (18, -34), (12, -18), (9, -2), (-8, 5)],
    [(-9, 43), (0, 46), (-4, 50), (8, 54), (18, 56), (30, 60), (28, 71), (45, 68), (60, 69),
     (90, 75), (130, 72), (160, 70), (178, 66), (162, 58), (142, 50), (135, 35), (122, 30),
     (108, 16), (100, 6), (92, 16), (80, 13), (72, 20), (61, 25), (48, 29), (44, 12), (38, 20),
     (34, 28), (26, 38), (12, 44)],
    [(113, -22), (122, -17), (136, -12), (146, -19), (150, -28), (147, -38), (140, -38),
     (129, -32), (115, -34)],
]
def proj(lon, lat):
    return (MX + 14 + (lon + 180) / 360 * (MW - 28),
            MY + 34 + (78 - lat) / 138 * (MH - 46))
for poly in CONTINENTS:
    pts = [proj(lon, lat) for lon, lat in poly]
    d.polygon(pts, fill=(168, 196, 168), outline=(110, 150, 120))
PINS = [(1, 31, 50), (2, -15, 13), (3, -98, 31), (4, 47, 25), (5, 57, 26), (6, 118, 26),
        (7, 66, 29), (9, 32, 49), (10, 51, 25), (11, 56, 25), (12, 43, 55), (13, 31, 49)]
PIN_OFF = {1: (-16, 3), 9: (-3, -15), 4: (-14, 8), 5: (15, -9), 10: (2, 13), 11: (17, 7), 12: (13, -8), 13: (13, 7)}
for n, lon, lat in PINS:
    px, py = proj(lon, lat)
    ox, oy = PIN_OFF.get(n, (0, 0)); px += ox; py += oy
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
    text(px, py, str(n), F(BOLD, 9), (255, 255, 255), "mm")
text(MX + 12, MY + MH - 16, "8 Bitcoin: global markets, no single pin", F(CONDR, 11), GREY)

# ---- ALSO rail (light, numbered 14-25) ----
ALSO = [
    (14, "MIDDLE EAST", "REPORTED", "Farasan pier hit; limited damage reported"),
    (15, "ASIA", "REPORTED", "950+ people secured at Reko Diq mine"),
    (16, "MARKETS", "REPORTED", "Quantum / AI fears weigh on crypto encryption"),
    (17, "AMERICAS", "REPORTED", "Waltz named White House press secretary"),
    (18, "MIDDLE EAST", "REPORTED", "Hezbollah's Qassem launches protest campaign"),
    (19, "TECH", "CLAIM", "China-linked hackers claim Artex breach; China denies"),
    (20, "AFRICA", "CONFIRMED", "Seven candidates on Gambia's marble ballot"),
    (21, "AMERICAS", "CONFIRMED", "Hasan killed 13 at Fort Hood in 2009"),
    (22, "AMERICAS · 4 DEC", "CONFIRMED", "Bolton gets 6 months prison (4 Dec final)"),
    (23, "MARKETS · 4 DEC", "CONFIRMED", "US jobs -6,000 in November (4 Dec final)"),
    (24, "AFRICA · 4 DEC", "CONFIRMED", "Tunisia migrants: 23 dead (4 Dec final)"),
    (25, "GULF", "CLAIM", "Hormuz cause disputed: friendly-fire claim vs SAM belief"),
]
AY = 174 if V_MAP == "bottom" else 354
ALSO_BG = (16, 34, 52) if V_ALSO == "dark" else (255, 248, 226)
ALSO_FG = (245, 248, 250) if V_ALSO == "dark" else INK
ALSO_KICK = (140, 210, 220) if V_ALSO == "dark" else TEAL
ALSO_LINE = (52, 78, 102) if V_ALSO == "dark" else LINE
d.rounded_rectangle([MX, AY, MX + MW, AY + 624], 10, fill=ALSO_BG, outline=LINE, width=2)
text(MX + 14, AY + 10, "ALSO TODAY", F(COND, 21), (255, 214, 130) if V_ALSO == "dark" else NAVY)
pill(MX + MW - 92, AY + 12, "14-25", TEAL)
yy = AY + 42
for n, kick, status, head in ALSO:
    num_badge(MX + 12, yy, n, bg=TEAL, r=11)
    text(MX + 42, yy - 1, kick, F(BOLD, 9.5), ALSO_KICK)
    pill(MX + MW - 108, yy - 2, status, STATUS_BG[status])
    yy = para(MX + 42, yy + 13, head, F(BOLD, 12.5), MW - 104, ALSO_FG, lh=14, max_lines=2)
    yy += 6
    if n != 25: d.line([MX + 14, yy - 4, MX + MW - 14, yy - 4], fill=ALSO_LINE, width=1)

# ---- Footer: DATE CHECK + legend ----
FOOT_BG = NAVY if V_FOOT == "dark" else (250, 244, 224)
FOOT_FG = (255, 255, 255) if V_FOOT == "dark" else INK
FOOT_SUB = (200, 218, 228) if V_FOOT == "dark" else GREY
d.rectangle([0, 986, W, H], fill=FOOT_BG)
text(14, 992, "DATE CHECK: Bolton, US jobs and Tunisia are 4 Dec finals, kept out of the leads.",
     F(BOLD, 13), FOOT_FG)
text(14, 1010, "Hormuz cause + Kaniv dam = CLAIM. Fort Hood = SCHEDULED, not yet carried out.",
     F(CONDR, 12.5), FOOT_SUB)
lx = 700
for label in ["CONFIRMED", "REPORTED", "CLAIM", "SCHEDULED"]:
    lx = pill(lx, 996, label, STATUS_BG[label]) + 8
text(1010, 1018, "Sources: wire + aggregator, cross-checked", F(CONDR, 11), FOOT_SUB, "ra")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print("wrote", out, img.size)

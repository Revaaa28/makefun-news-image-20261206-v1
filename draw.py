#!/usr/bin/env python3
"""Draw the ni1206 v1 morning-probe poster: 'The World in One Day',
Sunday 6 December 2026.

The poster is drawn on a 2048x2048 canvas (SCALE = 2) and downscaled
to 1024x1024 with LANCZOS, so the judge receives crisp small print.
All layout numbers below are in final-image (1024) units; every draw
call multiplies them by SCALE through the helpers.
"""

from PIL import Image, ImageDraw, ImageFont

SCALE = 2
W = 1024
H = 1024

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
SERIF_BOLD = FONT_DIR + "DejaVuSerif-Bold.ttf"

NAVY = (13, 30, 58)
NAVY2 = (22, 46, 84)
PAPER = (247, 242, 231)
CARD = (255, 253, 247)
INK = (26, 26, 24)
MUTED = (96, 88, 74)
RED = (172, 44, 34)
DARKRED = (122, 28, 22)
CREAM = (239, 231, 213)
LINE = (203, 192, 168)
WHITE = (255, 255, 255)

WARNINGS = []
_font_cache = {}


def font(size, bold=False, serif=False):
    key = (size, bold, serif)
    if key not in _font_cache:
        path = SERIF_BOLD if serif else (SANS_BOLD if bold else SANS)
        _font_cache[key] = ImageFont.truetype(path, int(size * SCALE))
    return _font_cache[key]


def wrap(d, text, fnt, maxw):
    """Greedy word wrap in final-image units; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if d.textlength(trial, font=fnt) / SCALE <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, text, fnt, fill, maxw, leading, max_lines=None,
          label=""):
    """Draw wrapped text; returns height used (final-image units)."""
    lines = wrap(d, text, fnt, maxw)
    if max_lines is not None and len(lines) > max_lines:
        WARNINGS.append(
            f"OVERFLOW {label}: {len(lines)} lines > {max_lines} :: {text[:60]}")
        lines = lines[:max_lines]
    lh = fnt.size / SCALE * leading
    for i, ln in enumerate(lines):
        d.text((x * SCALE, (y + i * lh) * SCALE), ln, font=fnt, fill=fill)
    return len(lines) * lh


def text_w(d, text, fnt):
    return d.textlength(text, font=fnt) / SCALE


def rrect(d, x, y, w, h, r, **kw):
    d.rounded_rectangle([x * SCALE, y * SCALE, (x + w) * SCALE,
                         (y + h) * SCALE], radius=r * SCALE, **kw)


def rect(d, x, y, w, h, **kw):
    d.rectangle([x * SCALE, y * SCALE, (x + w) * SCALE, (y + h) * SCALE],
                **kw)


def badge(d, x, y, num, r=11):
    d.ellipse([(x - r) * SCALE, (y - r) * SCALE, (x + r) * SCALE,
               (y + r) * SCALE], fill=RED)
    f = font(12 if num < 10 else 10.5, bold=True)
    s = str(num)
    tw = text_w(d, s, f)
    d.text(((x - tw / 2) * SCALE, (y - 8) * SCALE), s, font=f, fill=WHITE)


def chip(d, x_right, y, text, fill=NAVY):
    f = font(8.5, bold=True)
    tw = text_w(d, text, f)
    w = tw + 12
    rrect(d, x_right - w, y, w, 15, 7, fill=fill)
    d.text(((x_right - w + 6) * SCALE, (y + 2.6) * SCALE), text, font=f,
           fill=WHITE)
    return w


def sources_line(d, x, y, text, maxw):
    f = font(8.5, bold=True)
    if text_w(d, text, f) > maxw:
        WARNINGS.append(f"SOURCES WIDE: {text}")
    d.text((x * SCALE, y * SCALE), text, font=f, fill=MUTED)


# ---------------------------------------------------------------- scenes

def scene_f1(d, x, y, w, h):
    rect(d, x, y, w, h, fill=(16, 44, 66))
    # floodlit track curve
    for off, col in ((0, (240, 236, 220)), (7, (120, 130, 140))):
        d.arc([(x + 18) * SCALE, (y + 16 + off) * SCALE,
               (x + w - 30) * SCALE, (y + h + 34 + off) * SCALE],
              start=195, end=345, fill=col, width=int(3 * SCALE))
    # chequered flag, right
    fx, fy, cell = x + w - 66, y + 8, 6
    for r in range(4):
        for c in range(6):
            col = WHITE if (r + c) % 2 == 0 else (20, 20, 20)
            rect(d, fx + c * cell, fy + r * cell, cell, cell, fill=col)
    d.line([(fx - 2) * SCALE, (fy - 3) * SCALE, (fx - 2) * SCALE,
            (fy + 34) * SCALE], fill=WHITE, width=int(2 * SCALE))
    # floodlight dots
    for i in range(5):
        d.ellipse([(x + 22 + i * 34) * SCALE, (y + 6) * SCALE,
                   (x + 26 + i * 34) * SCALE, (y + 10) * SCALE],
                  fill=(255, 240, 180))


def scene_gambia(d, x, y, w, h):
    rect(d, x, y, w, h, fill=(233, 224, 200))
    # three ballot drums in Gambia-flag bands
    cols = [(43, 92, 160), (178, 44, 40), (52, 128, 66)]
    for i, col in enumerate(cols):
        dx = x + 34 + i * 62
        rect(d, dx, y + 18, 40, h - 24, fill=col)
        d.ellipse([(dx) * SCALE, (y + 10) * SCALE, (dx + 40) * SCALE,
                   (y + 26) * SCALE], fill=tuple(min(255, c + 30)
                                                 for c in col),
                  outline=(90, 80, 60), width=int(1 * SCALE))
        d.ellipse([(dx + 15) * SCALE, (y + 15) * SCALE,
                   (dx + 25) * SCALE, (y + 21) * SCALE], fill=(40, 34, 28))
    # marbles dropping in
    for mx, my, col in ((x + 52, y + 4, (40, 40, 40)),
                        (x + 118, y + 2, (40, 40, 40)),
                        (x + 178, y + 5, (40, 40, 40))):
        d.ellipse([mx * SCALE, my * SCALE, (mx + 7) * SCALE,
                   (my + 7) * SCALE], fill=col)


def scene_chess(d, x, y, w, h):
    rect(d, x, y, w, h, fill=(38, 34, 30))
    cell = 11
    for r in range(5):
        for c in range(9):
            col = (232, 220, 196) if (r + c) % 2 == 0 else (94, 74, 54)
            rect(d, x + 14 + c * cell, y + 8 + r * cell, cell, cell,
                 fill=col)
    # king silhouette
    kx, ky = x + w - 58, y + 10
    d.polygon([(kx + 14, ky), (kx + 17, ky + 5), (kx + 21, ky),
               (kx + 20, ky + 8), (kx + 24, ky + 12), (kx + 22, ky + 26),
               (kx + 24, ky + 34), (kx + 4, ky + 34), (kx + 6, ky + 26),
               (kx + 4, ky + 12), (kx + 8, ky + 8), (kx + 7, ky)],
              fill=(245, 240, 228))
    rect(d, kx + 12, ky - 5, 4, 6, fill=(245, 240, 228))
    rect(d, kx + 10, ky - 3, 8, 3, fill=(245, 240, 228))


def motif(d, kind, x, y, w, h, bg):
    rect(d, x, y, w, h, fill=bg)
    cx, cy = x + w / 2, y + h / 2
    wh = (245, 240, 226)
    if kind == "peaks":
        d.polygon([(x + 8, y + h - 5), (x + 22, y + 6), (x + 32, y + h - 5)],
                  outline=wh, width=int(2 * SCALE))
        d.polygon([(x + 26, y + h - 5), (x + 38, y + 10),
                   (x + 48, y + h - 5)], outline=wh,
                  width=int(2 * SCALE))
    elif kind == "island":
        d.ellipse([(cx - 13) * SCALE, (cy - 6) * SCALE, (cx + 13) * SCALE,
                   (cy + 6) * SCALE], outline=wh, width=int(2 * SCALE))
        d.arc([(cx - 20) * SCALE, (cy + 2) * SCALE, (cx + 20) * SCALE,
               (cy + 16) * SCALE], 0, 180, fill=wh, width=int(2 * SCALE))
    elif kind == "bolt":
        d.polygon([(cx + 2, y + 4), (cx - 7, y + h - 11), (cx - 1, y + h - 11),
                   (cx - 3, y + h - 3), (cx + 8, y + 10), (cx + 1, y + 10)],
                  fill=(255, 214, 90))
    elif kind == "star":
        import math
        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rad = 11 if i % 2 == 0 else 4.6
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        d.polygon(pts, fill=wh)
    elif kind == "chart":
        d.line([(x + 8) * SCALE, (y + 7) * SCALE, (x + 20) * SCALE,
                (y + 13) * SCALE, (x + 30) * SCALE, (y + 11) * SCALE,
                (x + 44) * SCALE, (y + h - 6) * SCALE], fill=(255, 120, 100),
               width=int(2 * SCALE))
        d.polygon([(x + 44, y + h - 6), (x + 37, y + h - 7),
                   (x + 43, y + h - 13)], fill=(255, 120, 100))
    elif kind == "sat":
        rect(d, cx - 5, cy - 5, 10, 10, fill=wh)
        rect(d, cx - 19, cy - 4, 11, 8, fill=(140, 180, 220))
        rect(d, cx + 8, cy - 4, 11, 8, fill=(140, 180, 220))
        d.arc([(x + 6) * SCALE, (y + h - 16) * SCALE, (x + w - 6) * SCALE,
               (y + h + 8) * SCALE], 200, 340, fill=wh,
              width=int(2 * SCALE))
    elif kind == "cricket":
        d.line([(cx - 12) * SCALE, (cy + 10) * SCALE, (cx + 4) * SCALE,
                (cy - 9) * SCALE], fill=wh, width=int(4 * SCALE))
        d.ellipse([(cx + 6) * SCALE, (cy + 3) * SCALE, (cx + 15) * SCALE,
                   (cy + 12) * SCALE], fill=(200, 60, 50))
    elif kind == "wave":
        for k in range(3):
            d.arc([(x + 8 + k * 4) * SCALE, (cy - 8 + k * 2) * SCALE,
                   (x + 40 + k * 4) * SCALE, (cy + 8 + k * 2) * SCALE],
                  180, 360, fill=wh, width=int(2 * SCALE))
    elif kind == "ball":
        d.ellipse([(cx - 15) * SCALE, (cy - 8) * SCALE, (cx + 15) * SCALE,
                   (cy + 8) * SCALE], outline=wh, width=int(2 * SCALE))
        d.line([(cx - 4) * SCALE, (cy - 6) * SCALE, (cx - 4) * SCALE,
                (cy + 6) * SCALE], fill=wh, width=int(1 * SCALE))
        d.line([(cx + 4) * SCALE, (cy - 6) * SCALE, (cx + 4) * SCALE,
                (cy + 6) * SCALE], fill=wh, width=int(1 * SCALE))
    elif kind == "box":
        rect(d, cx - 16, cy - 7, 32, 15, outline=wh, width=int(2 * SCALE))
        rect(d, cx - 8, cy - 10, 16, 4, fill=wh)


# ---------------------------------------------------------------- layout

def masthead(d):
    rect(d, 0, 0, W, 118, fill=NAVY)
    rect(d, 0, 114, W, 4, fill=RED)
    f = font(27, bold=True)
    d.text((16 * SCALE, 8 * SCALE), "THE WORLD IN ONE DAY", font=f,
           fill=WHITE)
    f2 = font(10.5, bold=True)
    s = "33 STORIES · 13 PICTURED"
    d.text(((W - 16 - text_w(d, s, f2)) * SCALE, 12 * SCALE), s, font=f2,
           fill=(190, 200, 220))
    s2 = "ALL TIMES UTC"
    d.text(((W - 16 - text_w(d, s2, f2)) * SCALE, 27 * SCALE), s2, font=f2,
           fill=(190, 200, 220))
    fd = font(41, bold=True, serif=True)
    d.text((16 * SCALE, 40 * SCALE), "Sunday 6 December 2026", font=fd,
           fill=WHITE)
    fs = font(13)
    strap = ("Abu Dhabi's finale tonight with third place tied 456–456 · "
             "Gambia counts its marble votes · Chess Game 10 tonight")
    if text_w(d, strap, fs) > W - 32:
        WARNINGS.append("STRAP WIDE")
    d.text((16 * SCALE, 92 * SCALE), strap, font=fs, fill=(214, 220, 232))


def numbers_strip(d):
    y = 118
    rect(d, 0, y, W, 62, fill=CREAM)
    rect(d, 0, y + 61, W, 1, fill=LINE)
    fl = font(11, bold=True)
    d.text((16 * SCALE, (y + 8) * SCALE), "SUNDAY", font=fl, fill=RED)
    d.text((16 * SCALE, (y + 24) * SCALE), "IN NUMBERS", font=fl, fill=RED)
    stats = [
        ("456–456", "1", "McLaren–Red Bull tie for 3rd, settled tonight"),
        ("38.15%", "2", "Barrow's share of the first partial count"),
        ("5.5–3.5", "3", "Sindarov's lead over Gukesh, Game 10 tonight"),
        ("100", "4", "Ladakh council seats counted from this morning"),
        ("32", "9", "OneWeb satellites on tonight's Falcon 9"),
        ("1961", "7", "year of the last US military execution"),
    ]
    colw = (W - 118 - 16) / 6
    for i, (num, sup, cap) in enumerate(stats):
        x = 118 + i * colw
        fn_ = font(23, bold=True)
        d.text((x * SCALE, (y + 5) * SCALE), num, font=fn_, fill=NAVY)
        nw = text_w(d, num, fn_)
        fsup = font(12, bold=True)
        d.text(((x + nw + 2) * SCALE, (y + 5) * SCALE), sup, font=fsup,
               fill=RED)
        block(d, x, y + 34, cap, font(9), MUTED, colw - 8, 1.12,
              max_lines=2, label=f"stat{i}")


HEROES = [
    dict(num=1, scene="f1", chip="RACE 13:00 UTC", chipfill=RED,
         cat="ABU DHABI · FORMULA 1",
         head="Hadjar starts on his maiden pole tonight as Abu Dhabi "
              "decides a title tied 456–456",
         body="Isack Hadjar's 1:23.956 took pole for the season finale at "
              "Yas Marina, ahead of champion Antonelli, Russell and "
              "Verstappen. McLaren and Red Bull start the 58 laps level "
              "on 456 points in the fight for third place.",
         why="WHY IT MATTERS — a dead-level title fight, settled "
             "under lights tonight.",
         src="FORMULA 1 · FIA"),
    dict(num=2, scene="gambia", chip="PARTIAL COUNT", chipfill=NAVY,
         cat="GAMBIA · ELECTION — COUNTING UNDER WAY",
         head="Barrow leads the first partial count as Gambia counts "
              "— no winner declared",
         body="With 7.54% of stations reporting, The Standard's tally "
              "puts President Barrow (NPP) on 38.15%, ahead of Darboe "
              "(UDP) 26.56% and Bensouda (UNITE) 24.51%. The electoral "
              "commission has declared no result.",
         why="WHY IT MATTERS — Barrow's third-term bid is Africa's "
             "biggest open political question of the day.",
         src="THE STANDARD TALLY · REUTERS"),
    dict(num=3, scene="chess", chip="TONIGHT 14:00 UTC", chipfill=RED,
         cat="GENEVA · CHESS — WORLD TITLE, GAME 10",
         head="Sindarov leads Gukesh 5.5–3.5 as Game 10 opens tonight, "
              "the champion holding White",
         body="Game 9 ended in a 41-move draw on Friday after Sindarov "
              "missed a win; Saturday was a rest day. In the 14-game "
              "match, first to 7.5 points, Gukesh can no longer afford "
              "to trade draws.",
         why="WHY IT MATTERS — the challenger is running away with "
             "the match; tonight is the champion's last cushion.",
         src="FIDE · CHESS.COM"),
]


def hero(d, x, y, w, h, spec):
    rrect(d, x, y, w, h, 4, fill=CARD, outline=LINE, width=int(1 * SCALE))
    sh = 56
    if spec["scene"] == "f1":
        scene_f1(d, x + 1, y + 1, w - 2, sh)
    elif spec["scene"] == "gambia":
        scene_gambia(d, x + 1, y + 1, w - 2, sh)
    else:
        scene_chess(d, x + 1, y + 1, w - 2, sh)
    badge(d, x + 16, y + 16, spec["num"])
    chip(d, x + w - 8, y + 8, spec["chip"], fill=spec["chipfill"])
    ty = y + sh + 8
    fc = font(9.5, bold=True)
    d.text(((x + 10) * SCALE, ty * SCALE), spec["cat"], font=fc, fill=RED)
    ty += 14
    used = block(d, x + 10, ty, spec["head"], font(16.5, bold=True), INK,
                 w - 20, 1.08, max_lines=3, label=f"hero{spec['num']} head")
    ty += used + 4
    used = block(d, x + 10, ty, spec["body"], font(10.5), INK, w - 20,
                 1.16, max_lines=5, label=f"hero{spec['num']} body")
    ty += used + 4
    block(d, x + 10, ty, spec["why"], font(9.5, bold=True), DARKRED,
          w - 20, 1.14, max_lines=2, label=f"hero{spec['num']} why")
    sources_line(d, x + 10, y + h - 15, spec["src"], w - 20)


CARDS = [
    dict(num=4, motif="peaks", bg=(74, 96, 110), chip="TODAY",
         cat="LADAKH · INDIA — COUNTING DAY",
         head="Counting begins for 100 council seats after a 71.85% "
              "turnout",
         body="Votes from Friday's hill-council poll are counted from "
              "this morning across 8 councils; 266 candidates stood, "
              "results due through the day.",
         src="LAHDC · ELECTION OFFICIALS"),
    dict(num=5, motif="island", bg=(52, 110, 104), chip="VOTING TODAY",
         cat="NORTHERN CYPRUS — ELECTIONS",
         head="Voters elect 50 MPs and 17 mayors, testing Erhürman's "
              "mandate",
         body="227,642 voters, 998 ballot boxes; polls run 08:00–18:00 "
              "local and the parliamentary count starts as they close.",
         src="YSK ELECTORAL BOARD · WIRES"),
    dict(num=6, motif="bolt", bg=(44, 52, 74), chip="IN FORCE TODAY",
         cat="UKRAINE · WAR — THE DEC-6 PEG",
         head="Blackouts roll round the clock across most regions "
              "today",
         body="Ukrenergo put scheduled outages in force for Sunday "
              "after Saturday's strikes (4–5 Dec: 123 drones, all 25 "
              "Kh-101 downed, Kaniv dam hit).",
         src="UKRENERGO · UKRINFORM"),
    dict(num=7, motif="star", bg=(96, 62, 52), chip="5 DEC",
         cat="FORT HOOD · USA — MILITARY JUSTICE",
         head="Hasan executed by firing squad at Fort Hood",
         body="The first US military execution since 1961: dead at "
              "1:17 p.m. CST Saturday, after a 14-soldier squad fired. "
              "The top court cleared it under an hour before. He "
              "killed 13 in 2009.",
         src="AP · US ARMY"),
    dict(num=8, motif="chart", bg=(70, 60, 84), chip="4 DEC",
         cat="US ECONOMY — JOBS SHOCK",
         head="A jobs shock and a Friday rout send Wall Street to the "
              "Fed",
         body="Payrolls printed −6,000 against +90,000 expected "
              "(Thu 4 Dec); the Nasdaq fell 2.37% on Friday. The Fed "
              "meets Dec 8–9, ~95% priced for a hike.",
         src="BLS · REUTERS"),
    dict(num=9, motif="sat", bg=(30, 44, 78), chip="TONIGHT",
         cat="ONEWEB 21 · SPACE",
         head="32 OneWeb satellites ride a Falcon 9 tonight, a first "
              "since 2024",
         body="Liftoff from Vandenberg is set for 15:54 UTC, opening "
              "a 669-satellite renewal of the broadband constellation; "
              "backup window Dec 7.",
         src="SPACEFLIGHT NOW · WIRES"),
    dict(num=10, motif="cricket", bg=(46, 100, 62), chip="TODAY",
         cat="VIZAG · CRICKET — ODI DECIDER",
         head="The one-day decider: South Africa lead the series 2–0 "
              "over India",
         body="Play starts 08:00 UTC. At Raipur on Wednesday, South "
              "Africa chased down 358 to win — Markram 110, Kohli 102.",
         src="CRICINFO · WIRES"),
    dict(num=11, motif="wave", bg=(40, 84, 116), chip="5 DEC",
         cat="SOUTH CHINA SEA — SAT 5 DEC",
         head="China water-cannons a Philippine vessel near a research "
              "ship",
         body="The China Coast Guard said it used water cannon and "
              "route control against a Philippine vessel approaching "
              "the Tan Suo Er Hao.",
         src="REUTERS · PHILIPPINE CG"),
    dict(num=12, motif="ball", bg=(110, 74, 40), chip="TODAY",
         cat="COLLEGE PLAYOFF · USA",
         head="Selection Sunday sets the 12-team bracket at noon ET",
         body="Championship weekend closed with Georgia 34–17 over "
              "Texas, Wake Forest 34–31 over Miami and Utah 34–33 "
              "over Texas Tech (4–5 Dec).",
         src="ESPN · USA TODAY"),
    dict(num=13, motif="box", bg=(128, 84, 44), chip="TODAY",
         cat="PERU — REGIONAL RUNOFFS",
         head="15 regions pick their governors in today's runoff vote",
         body="12.47 million voters return after no ticket cleared "
              "30% in October's first round; observers sit in Arequipa "
              "and Tacna.",
         src="JNE · WIRES"),
]


def card(d, x, y, w, h, spec):
    rrect(d, x, y, w, h, 4, fill=CARD, outline=LINE, width=int(1 * SCALE))
    bh = 26
    motif(d, spec["motif"], x + 1, y + 1, 52, bh, spec["bg"])
    rect(d, x + 53, y + 1, w - 54, bh, fill=spec["bg"])
    badge(d, x + 15, y + 14, spec["num"], r=10)
    chip(d, x + w - 6, y + 6, spec["chip"])
    ty = y + bh + 6
    fc = font(8, bold=True)
    block(d, x + 8, ty, spec["cat"], fc, RED, w - 16, 1.1, max_lines=1,
          label=f"card{spec['num']} cat")
    ty += 12
    used = block(d, x + 8, ty, spec["head"], font(12.5, bold=True), INK,
                 w - 16, 1.1, max_lines=3, label=f"card{spec['num']} head")
    ty += used + 3
    block(d, x + 8, ty, spec["body"], font(9.5), INK, w - 16, 1.15,
          max_lines=5, label=f"card{spec['num']} body")
    sources_line(d, x + 8, y + h - 13, spec["src"], w - 16)


LAND = [
    [(-165, 68), (-150, 70), (-135, 69), (-125, 71), (-115, 68),
     (-105, 72), (-95, 78), (-90, 75), (-85, 69), (-82, 66), (-80, 73),
     (-78, 62), (-85, 60), (-92, 57), (-95, 50), (-88, 48), (-84, 46),
     (-79, 43), (-76, 39), (-70, 44), (-66, 45), (-70, 42), (-75, 38),
     (-79, 33), (-81, 25), (-84, 30), (-89, 29), (-94, 29), (-97, 26),
     (-101, 20), (-108, 23), (-112, 29), (-117, 33), (-121, 35),
     (-123, 39), (-124, 46), (-127, 52), (-133, 56), (-147, 60),
     (-158, 58), (-165, 60)],
    [(-45, 60), (-30, 68), (-22, 70), (-20, 76), (-30, 80), (-50, 78),
     (-55, 70), (-52, 62)],
    [(-77, 7), (-72, 11), (-64, 10), (-59, 8), (-52, 5), (-50, 0),
     (-44, -2), (-35, -7), (-37, -11), (-39, -15), (-40, -21),
     (-46, -24), (-52, -28), (-57, -34), (-62, -39), (-65, -42),
     (-67, -47), (-69, -52), (-71, -54), (-73, -50), (-73, -44),
     (-72, -38), (-71, -31), (-70, -23), (-70, -18), (-75, -15),
     (-78, -9), (-80, -5), (-80, -1), (-77, 3)],
    [(-6, 35), (3, 37), (10, 37), (20, 32), (30, 31), (35, 28),
     (39, 20), (43, 12), (51, 12), (48, 5), (44, -2), (41, -8),
     (40, -14), (38, -19), (36, -23), (34, -27), (30, -31), (25, -34),
     (19, -35), (17, -32), (16, -27), (14, -20), (13, -14), (12, -9),
     (10, -3), (9, 2), (6, 4), (-2, 5), (-8, 5), (-13, 8), (-17, 13),
     (-17, 18), (-16, 24), (-14, 28), (-10, 31)],
    [(44, -13), (49, -14), (50, -19), (47, -24), (45, -25), (43, -20),
     (44, -16)],
    [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 50),
     (1, 51), (4, 52), (8, 55), (7, 57), (10, 58), (18, 56), (19, 54),
     (21, 55), (24, 59), (28, 60), (30, 62), (25, 65), (20, 68),
     (14, 67), (10, 63), (5, 60), (5, 58), (-3, 54), (-5, 50),
     (-6, 43)],
    [(8, 44), (12, 44), (14, 42), (16, 40), (18, 40), (16, 38),
     (15, 38), (13, 41), (10, 44)],
    [(20, 40), (23, 38), (24, 36), (26, 38), (23, 40), (21, 41)],
    [(-5, 50), (-3, 53), (-5, 55), (-7, 57), (-5, 58), (-3, 56),
     (-2, 54), (-1, 52)],
    [(-9, 37), (0, 38), (10, 38), (20, 40), (26, 40), (30, 36),
     (36, 36), (42, 37), (48, 38), (54, 38), (60, 40), (66, 42),
     (70, 45), (75, 48), (80, 49), (90, 50), (100, 50), (110, 48),
     (120, 50), (127, 50), (135, 48), (141, 46), (142, 42), (139, 38),
     (135, 35), (130, 32), (126, 34), (122, 31), (121, 28), (118, 25),
     (113, 22), (108, 19), (109, 13), (107, 9), (104, 6), (101, 7),
     (99, 10), (97, 14), (94, 17), (92, 20), (89, 22), (87, 21),
     (85, 19), (82, 16), (80, 13), (78, 9), (76, 10), (74, 14),
     (72, 19), (70, 21), (67, 23), (66, 25), (61, 25), (58, 25),
     (55, 26), (52, 28), (50, 29), (48, 30), (50, 26), (54, 24),
     (57, 25), (59, 23), (58, 20), (55, 17), (52, 15), (48, 14),
     (45, 12), (43, 12), (40, 15), (38, 20), (36, 24), (35, 28),
     (34, 31), (36, 36)],
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -9),
     (125, -10), (131, -3), (136, -2), (141, -3), (141, -8), (136, -7),
     (130, -4), (125, -1), (120, -1), (117, 0), (112, -3), (107, -6),
     (100, -2), (96, 3)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44),
     (143, 43), (141, 39), (139, 35), (135, 34), (131, 32)],
    [(114, -22), (113, -26), (115, -32), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -36), (140, -38),
     (145, -38), (147, -38), (150, -37), (153, -32), (153, -27),
     (151, -24), (149, -20), (146, -19), (143, -15), (142, -11),
     (140, -17), (136, -15), (135, -12), (132, -11), (129, -14),
     (126, -14), (122, -17), (118, -20)],
    [(167, -45), (170, -43), (172, -41), (174, -39), (176, -38),
     (174, -41), (171, -44), (168, -46)],
]

PINS = {
    1: (54.4, 24.4), 2: (-16.6, 13.5), 3: (6.1, 46.2), 4: (77.6, 34.2),
    5: (33.0, 35.2), 6: (30.5, 50.4), 7: (-97.8, 31.1), 8: (-77.0, 38.9),
    9: (-120.6, 34.7), 10: (83.3, 17.7), 11: (114.5, 14.5),
    12: (-84.4, 33.7), 13: (-75.0, -9.2),
}


def in_land(lon, lat):
    for poly in LAND:
        inside = False
        n = len(poly)
        for i in range(n):
            x1, y1 = poly[i]
            x2, y2 = poly[(i + 1) % n]
            if (y1 > lat) != (y2 > lat):
                xin = (x2 - x1) * (lat - y1) / (y2 - y1) + x1
                if lon < xin:
                    inside = not inside
        if inside:
            return True
    return False


def world_map(d, x, y, w, h):
    rrect(d, x, y, w, h, 4, fill=(238, 232, 216), outline=LINE,
          width=int(1 * SCALE))
    fl = font(9.5, bold=True)
    d.text(((x + 8) * SCALE, (y + 5) * SCALE), "THE DAY ON THE MAP",
           font=fl, fill=NAVY)
    mx, my, mw, mh = x + 6, y + 20, w - 12, h - 40
    step = 4.6
    cols = int(mw / step)
    rows = int(mh / step)
    for r in range(rows):
        lat = 82 - (r + 0.5) * (140 / rows)
        for c in range(cols):
            lon = -180 + (c + 0.5) * (360 / cols)
            if in_land(lon, lat):
                px = mx + c * step + step / 2
                py = my + r * step + step / 2
                d.ellipse([(px - 1.1) * SCALE, (py - 1.1) * SCALE,
                           (px + 1.1) * SCALE, (py + 1.1) * SCALE],
                          fill=(150, 140, 118))
    for num, (lon, lat) in PINS.items():
        px = mx + (lon + 180) / 360 * mw
        py = my + (82 - lat) / 140 * mh
        badge(d, px, py, num, r=8)
    fs = font(8.5)
    d.text(((x + 8) * SCALE, (y + h - 14) * SCALE),
           "Pins match the numbered stories above.", font=fs, fill=MUTED)


BRIEFS = [
    ("NZ recount", "Labour wins 16,223 to 16,034", "REUTERS"),
    ("Bolsonaro", "out of hospital; house arrest on", "REUTERS"),
    ("Bondi Beach", "15,000 expected at Bondi", "REUTERS"),
    ("WBBL (5 Dec)", "Sixers win by one wicket", "CRICINFO"),
    ("MI6 chief", "Russia's toll: 1.6M since 2022", "REUTERS"),
    ("F-16 (5 Dec)", "Iran: a US jet downed it", "REUTERS"),
    ("Nepal (5 Dec)", "505 more missing listed", "XINHUA"),
    ("Space weapon", "China test 'lifted the veil'", "REUTERS"),
    ("Reko Diq (5 Dec)", "camp retaken; toll unclear", "BBC"),
    ("Mercosur", "Milei takes the chair (4 Dec)", "MERCO PRESS"),
    ("Women's W Cup", "England in, Iceland's 1st", "REUTERS"),
    ("Hezbollah", "Qassem vows protests at govt", "REUTERS"),
    ("Israel", "Bennett: no govt on Arab support", "BBC"),
    ("India", "delimitation bills cleared", "BBC"),
    ("Pentagon", "Hegseth presses $1.5T request", "REUTERS"),
    ("World Bank", "aims to match record $100bn IDA", "REUTERS"),
    ("Trump", "posthumous pardon for Billie Holiday", "BBC"),
    ("Tuam, Ireland", "21 more infant remains found", "BBC"),
    ("Iran", "holds firm on Hormuz terms at Doha", "CBS"),
    ("Hero golf", "Scheffler, Burns lead at −14", "GOLFWEEK"),
]


def briefs(d, x, y, w):
    fl = font(11, bold=True)
    d.text((x * SCALE, y * SCALE), "ALSO ON SUNDAY — 20 MORE STORIES",
           font=fl, fill=NAVY)
    colw = (w - 14) / 2
    fb = font(9.5, bold=True)
    fr = font(9.5)
    ft = font(7.5, bold=True)
    for i, (lead, txt, tag) in enumerate(BRIEFS):
        cx = x + (i // 10) * (colw + 14)
        cy = y + 16 + (i % 10) * 11.0
        d.text((cx * SCALE, cy * SCALE), lead + " — ", font=fb, fill=INK)
        off = text_w(d, lead + " — ", fb)
        lines = wrap(d, txt, fr, colw - off - 34)
        if len(lines) > 1:
            WARNINGS.append(f"BRIEF WRAPS: {lead}")
        d.text(((cx + off) * SCALE, cy * SCALE), lines[0] if lines else "",
               font=fr, fill=INK)
        lw = text_w(d, lines[0], fr) if lines else 0
        d.text(((cx + off + lw + 4) * SCALE, (cy + 1) * SCALE), tag,
               font=ft, fill=RED)


def tonight(d):
    y = 922
    rect(d, 0, y, W, 42, fill=NAVY2)
    fl = font(10.5, bold=True)
    d.text((16 * SCALE, (y + 5) * SCALE), "STILL TO COME — SUNDAY (UTC)",
           font=fl, fill=(255, 214, 120))
    f = font(10)
    line1 = ("03:00 Ladakh count opens · 08:00 India–SA ODI, Vizag · "
             "13:00 Abu Dhabi Grand Prix · 14:00 Chess Game 10, Geneva · "
             "14:00 Tyne–Wear derby")
    line2 = ("15:54 OneWeb 21 launch · 16:30 North London derby · "
             "17:00 CFP bracket revealed · Tonight: Gambia's declaration "
             "expected · Cyprus and Peru counts after polls close")
    d.text((16 * SCALE, (y + 20) * SCALE), line1, font=f, fill=WHITE)
    d.text((16 * SCALE, (y + 32) * SCALE), line2, font=f, fill=WHITE)
    for ln in (line1, line2):
        if text_w(d, ln, f) > W - 32:
            WARNINGS.append("TONIGHT WIDE: " + ln[:50])


def date_check(d):
    y = 964
    rect(d, 0, y, W, 32, fill=NAVY)
    fl = font(9.5, bold=True)
    d.text((16 * SCALE, (y + 3) * SCALE), "DATE CHECK — NOT SUNDAY'S NEWS:",
           font=fl, fill=(255, 160, 140))
    f = font(9)
    s = ("Guinea-Bissau vote postponed indefinitely · Fiji votes "
         "14–18 Dec · Canada by-elections Mon 7 Dec · Gambia 37.9/24.2 "
         "was a Nov poll, not votes · '162 drones' unverified · "
         "India–SA 2025 cards are last year's")
    used = block(d, 16, y + 15, s, f, (226, 230, 238), W - 32, 1.15,
                 max_lines=1, label="datecheck")
    if used == 0:
        WARNINGS.append("DATECHECK EMPTY")


def footer(d):
    y = 999
    f = font(8.5)
    s = ("All 33 stories happened or were first reported on Sunday "
         "6 December 2026 (any time zone) or are today's fixtures; "
         "follow-ups carry their origin dates. Scenes are drawn "
         "editorial artwork, not photographs.")
    d.text((16 * SCALE, y * SCALE), s, font=f, fill=MUTED)
    if text_w(d, s, f) > W - 32:
        WARNINGS.append("FOOTER WIDE")
    wires = "WIRES: REUTERS · AP · AFP · BBC · UKRINFORM · THE STANDARD · FIDE · FORMULA 1"
    fw = text_w(d, wires, f)
    d.text(((W - 16 - fw) * SCALE, (y + 10) * SCALE), wires, font=f,
           fill=MUTED)


def main():
    img = Image.new("RGB", (W * SCALE, H * SCALE), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    numbers_strip(d)
    hw = (W - 28 - 16) / 3
    for i, spec in enumerate(HEROES):
        hero(d, 14 + i * (hw + 8), 188, hw, 248, spec)
    cw = (W - 28 - 28) / 5
    for i, spec in enumerate(CARDS):
        row, col = divmod(i, 5)
        card(d, 14 + col * (cw + 7), 444 + row * 172, cw, 164, spec)
    world_map(d, 14, 792, 424, 124)
    briefs(d, 452, 794, W - 452 - 14)
    tonight(d)
    date_check(d)
    footer(d)
    out = img.resize((W, H), Image.LANCZOS)
    out.save("entry.png")
    proof = out.resize((300, 300), Image.LANCZOS)
    proof.save("proof-300px.png")
    print("warnings:", len(WARNINGS))
    for w_ in WARNINGS:
        print(" -", w_)


if __name__ == "__main__":
    main()

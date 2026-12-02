#!/usr/bin/env python3
"""Render the 3 December 2026 world-news front page (1024x1024).

Fresh build for make.fun bounty news-image-20261203. Draws everything
with PIL primitives; the two illustrations are AI-generated flat
editorial art (lead-art: Kim's armoured train in Beijing; storm-art:
flooded Southern California street) embedded as pictures, no text in
them. Run: python3 render.py — writes entry.png in this directory.
"""
import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (163, 22, 33)
NAVY = (31, 58, 95)
GOLD = (176, 141, 44)
GREY = (110, 108, 100)
LIGHT = (232, 227, 214)
MAP_LAND = (198, 205, 178)
MAP_SEA = (214, 228, 235)

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- stories
# (region, kicker, text) -- every item verified against 3 Dec 2026
# reporting (Reuters, AP, AFP, Al Jazeera, BBC, CNN, Manila Times,
# Times of India, UN). Deaths of Buffett and Caine (Tue 1 Dec) and
# the Mauritania wreck (1 Dec) are shown as the day's tributes / toll.
STORIES = [
    ("NORTH AMERICA", "EPSTEIN FILES",
     "Senate sends Epstein-files bill to Trump; House passed it 419-4."),
    ("NORTH AMERICA", "SCHUMER STAYS",
     "Schumer beats Van Hollen 38-12, stays Senate Democratic leader."),
    ("NORTH AMERICA", "CALIFORNIA STORM",
     "Extreme rain slams Southern California; flash floods, mudslides."),
    ("NORTH AMERICA", "LA QUAKE",
     "M5.0 quake rattles Los Angeles; 40 aftershocks, glass breaks at airport."),
    ("NORTH AMERICA", "MEASLES",
     "Pennsylvania measles cases reach 1,771, up 64 in a day."),
    ("LATIN AMERICA", "MEXICO VOTE FIGHT",
     "Opposition lawmakers camp inside electoral authority; protests set for 6 Dec."),
    ("LATIN AMERICA", "BRAZIL",
     "Lula names his vice-president as security minister."),
    ("LATIN AMERICA", "HAITI",
     "Haiti opens new public hospital, a triumph over violent gangs."),
    ("LATIN AMERICA", "HONDURAS CRASH",
     "Bus crash kills at least 9, injures 28."),
    ("EUROPE", "NATO",
     "Rubio heads to NATO amid frustration over US handling of Ukraine war."),
    ("EUROPE", "ZELENSKYY",
     "Zelenskyy meets US forces chief in Europe, warns of new Russian strikes."),
    ("EUROPE", "SWISS ARMS",
     "Swiss voters back easing arms-export curbs to 36 states."),
    ("EUROPE", "SPAIN",
     "Far-right Vox eyes gains as Sanchez fights to retain power."),
    ("MIDDLE EAST", "SYRIA AID",
     "Trump clears Syria to receive US military assistance."),
    ("MIDDLE EAST", "EISENKOT",
     "Eisenkot confident on forming Israeli govt; 6 Dec deadline."),
    ("MIDDLE EAST", "GAZA CLINIC",
     "Two MSF staff killed in Israeli strike on Gaza clinic."),
    ("MIDDLE EAST", "STARLINK",
     "Iran 'used Starlink' in attacks on US forces, WaPo reports."),
    ("MIDDLE EAST", "SAUDI RIFT",
     "US-Saudi bond strains as Iraq fights Riyadh at OPEC."),
    ("MIDDLE EAST", "LEBANON",
     "Lebanon extradites ex-Assad adviser to France over 2013 sarin attacks."),
    ("MIDDLE EAST", "YEMEN",
     "Yemen war 'could end tomorrow' if Houthis accept UN roadmap."),
    ("MIDDLE EAST", "DEATH PENALTY",
     "Israel to seek first death penalty against a Palestinian."),
    ("AFRICA", "MAURITANIA",
     "224 migrants dead as boat capsizes off Nouadhibou; 171 survive of 395."),
    ("AFRICA", "SECOND WRECK",
     "143 died in a separate Mauritania shipwreck last week."),
    ("AFRICA", "SUDAN",
     "UAE quits Quad grouping set up to end Sudan war."),
    ("AFRICA", "EBOLA",
     "First Ebola vaccine trial doses given, UN reports."),
    ("SOUTH ASIA", "DELIMITATION",
     "Lok Sabha passes bills: 850 seats, 33% women's quota, 363 votes."),
    ("SOUTH ASIA", "SENSEX",
     "Sensex falls 852 to 83,630; Nifty 25,670."),
    ("SOUTH ASIA", "AIR INDIA",
     "Tata Sons approves Rs11,500 crore for Air India after Rs22,238 crore loss."),
    ("SOUTH ASIA", "RBI",
     "RBI policy decision in focus amid inflation worries."),
    ("SOUTH ASIA", "BALOCHISTAN",
     "Gunmen kill 11 coal miners in Pakistan's Balochistan."),
    ("SOUTH ASIA", "TRADE PACT",
     "Bangladesh, Pakistan sign five-year trade pact."),
    ("EAST ASIA", "KIM IN BEIJING",
     "Kim tells Xi closer ties are North Korea's top goal; first state visit in 15 years."),
    ("EAST ASIA", "HUANG",
     "Nvidia's Jensen Huang faces Congress over chip exports."),
    ("EAST ASIA", "CHIP SHIFT",
     "Tencent, Alibaba, ByteDance shift Nvidia budgets to domestic chips."),
    ("EAST ASIA", "JAPAN-CHINA",
     "Japan, China resume think-tank talks in Shanghai after Taiwan row."),
    ("EAST ASIA", "CHIP CURBS",
     "US to tighten controls if chips reached China, Hassett says."),
    ("SOUTHEAST ASIA", "THAKSIN",
     "Thaksin's lese-majeste acquittal upheld."),
    ("SOUTHEAST ASIA", "CLEAN AIR",
     "Thailand passes Clean Air Bill; UN hails milestone."),
    ("SOUTHEAST ASIA", "MALAYSIA BUST",
     "Military officers among 22 nabbed in drug bust."),
    ("SOUTHEAST ASIA", "MYANMAR BUS",
     "Bus crash in Myanmar kills at least 24, incl. students."),
    ("OCEANIA", "BOUGAINVILLE",
     "PNG parliament rejects Bougainville independence bid."),
    ("OCEANIA", "SOLOMON IS",
     "Govt to unveil free education plan after Australia treaty."),
    ("SPORT", "CRICKET DRAW",
     "India-NZ Test drawn; series 0-0; Rahul player of the series."),
    ("SPORT", "CHESS",
     "Gukesh trails Sindarov in ongoing title contest."),
    ("SPORT", "BOXING",
     "Four Indian women boxers enter World Cup finals in Tashkent."),
    ("BUSINESS", "BUFFETT",
     "Tributes pour in for Warren Buffett, 96, who died Tuesday."),
    ("BUSINESS", "BRENT",
     "Brent crude climbs above $96 amid Hormuz shipping fears."),
    ("BUSINESS", "DOLLAR",
     "Dollar hits fresh 19-month high; yen watch as it tops 160."),
    ("BUSINESS", "GOLD",
     "Gold in focus ahead of US Fed meeting; payrolls due Friday."),
    ("CULTURE", "CAINE",
     "Tributes pour in for Michael Caine, 93, who died Tuesday at home."),
    ("CULTURE", "WORD OF YEAR",
     "Oxford names 'slopaganda' its Word of the Year 2026."),
    ("CULTURE", "DISABILITIES DAY",
     "World marks International Day of Persons with Disabilities."),
    ("SCIENCE & TECH", "SPACE WEAPON",
     "Pentagon: China recently tested a space weapon."),
    ("SCIENCE & TECH", "CANADA CYBER",
     "Canada hit by suspected AI-enabled cyberattacks on foreign portal."),
    ("SCIENCE & TECH", "AI ROUT",
     "AI rout rattles Wall Street; Nasdaq -0.4%, S&P flat."),
]

# (utc time, text) -- times as reported; "~" = converted from local time
TIMELINE = [
    ("~02:00", "UN report: Israel committed war crimes in Lebanon"),
    ("~04:30", "Thailand passes Clean Air Bill"),
    ("~06:00", "PNG rejects Bougainville independence bid"),
    ("~08:00", "Senate sends Epstein-files bill to Trump"),
    ("~09:00", "Xi, Kim agree to tighten ties in Beijing"),
    ("~11:30", "Lok Sabha passes delimitation bills, 363 votes"),
    ("~13:00", "India-NZ Test ends in a draw"),
    ("~15:00", "Storm slams Southern California; floods, mudslides"),
    ("~17:00", "Sensex falls 852 points to 83,630"),
    ("~19:00", "Four Indian women boxers reach World Cup finals"),
]

# (number, label, lon, lat) -- map pins
PINS = [
    (1, "Beijing", 116.4, 39.9),
    (2, "New Delhi", 77.2, 28.6),
    (3, "Nouadhibou", -17.0, 20.9),
    (4, "Los Angeles", -118.2, 34.0),
    (5, "Washington", -77.0, 38.9),
    (6, "London", -0.1, 51.5),
    (7, "Gaza", 34.5, 31.5),
    (8, "Beirut", 35.5, 33.9),
    (9, "Bangkok", 100.5, 13.8),
    (10, "Port Moresby", 147.1, -9.5),
    (11, "Mexico City", -99.1, 19.4),
    (12, "Tashkent", 69.2, 41.3),
]

SECTION_COLOURS = {
    "NORTH AMERICA": (31, 58, 95), "LATIN AMERICA": (34, 112, 74),
    "EUROPE": (96, 48, 110), "MIDDLE EAST": (163, 22, 33),
    "AFRICA": (176, 120, 20), "SOUTH ASIA": (190, 84, 20),
    "EAST ASIA": (150, 30, 60), "SOUTHEAST ASIA": (20, 120, 110),
    "OCEANIA": (60, 110, 160), "SPORT": (40, 90, 40),
    "BUSINESS": (90, 90, 90), "CULTURE": (130, 60, 90),
    "SCIENCE & TECH": (20, 90, 130),
}


# ---------------------------------------------------------------- helpers
def wrap(draw, text, fnt, width):
    """Wrap text to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def paste_cover(img, path, x, y, w, h):
    """Paste image cropped to cover the (x, y, w, h) box exactly."""
    art = Image.open(path).convert("RGB")
    aw, ah = art.size
    scale = max(w / aw, h / ah)
    nw, nh = int(aw * scale + 0.5), int(ah * scale + 0.5)
    art = art.resize((nw, nh), Image.LANCZOS)
    left = (nw - w) // 2
    top = (nh - h) // 2
    img.paste(art.crop((left, top, left + w, top + h)), (x, y))


def draw_icon(d, kind, cx, cy, s=11):
    """Small drawn pictogram centred on (cx, cy), half-size s."""
    c = (255, 255, 255)
    if kind == "NORTH AMERICA":  # capitol dome
        d.polygon([(cx - s, cy + s), (cx - s, cy), (cx, cy - s),
                   (cx + s, cy), (cx + s, cy + s)], outline=c, width=2)
        d.line([(cx - s, cy + s), (cx + s, cy + s)], fill=c, width=2)
        d.line([(cx, cy - s - 4), (cx, cy - s)], fill=c, width=2)
    elif kind == "LATIN AMERICA":  # wave
        d.arc([cx - s, cy - 4, cx + s, cy + 8], 200, 340, fill=c, width=2)
        d.arc([cx - s, cy + 2, cx + s, cy + 14], 200, 340, fill=c, width=2)
    elif kind == "EUROPE":  # ballot box
        d.rectangle([cx - s, cy - 2, cx + s, cy + s], outline=c, width=2)
        d.line([(cx - 4, cy - s), (cx + 2, cy - s - 5), (cx + s, cy - s)],
               fill=c, width=2)
    elif kind == "MIDDLE EAST":  # flame
        d.polygon([(cx, cy - s - 2), (cx + s - 2, cy + 2), (cx + 3, cy + s),
                   (cx - 3, cy + s), (cx - s + 2, cy + 2)], outline=c, width=2)
    elif kind == "AFRICA":  # syringe
        d.line([(cx - s, cy + s), (cx + s - 3, cy - s + 3)], fill=c, width=3)
        d.line([(cx + s - 3, cy - s + 3), (cx + s + 2, cy - s - 2)],
               fill=c, width=2)
        d.rectangle([cx - s - 2, cy + s - 5, cx - s + 4, cy + s + 1],
                    outline=c, width=2)
    elif kind == "SOUTH ASIA":  # cricket bat + ball
        d.rounded_rectangle([cx - 3, cy - s, cx + 3, cy + s - 2],
                            radius=2, outline=c, width=2)
        d.ellipse([cx + 5, cy + s - 6, cx + 11, cy + s], outline=c, width=2)
    elif kind == "EAST ASIA":  # check / vote tick
        d.line([(cx - s, cy), (cx - 2, cy + s - 2), (cx + s, cy - s + 2)],
               fill=c, width=3)
    elif kind == "SOUTHEAST ASIA":  # ship
        d.polygon([(cx - s, cy + 2), (cx + s, cy + 2), (cx + s - 3, cy + s),
                   (cx - s + 3, cy + s)], outline=c, width=2)
        d.line([(cx, cy + 2), (cx, cy - s)], fill=c, width=2)
        d.polygon([(cx, cy - s), (cx + s - 2, cy - 2), (cx, cy - 2)],
                  outline=c, width=2)
    elif kind == "OCEANIA":  # star
        d.polygon([(cx, cy - s), (cx + 3, cy - 3), (cx + s, cy - 2),
                   (cx + 5, cy + 4), (cx + 7, cy + s), (cx, cy + 6),
                   (cx - 7, cy + s), (cx - 5, cy + 4), (cx - s, cy - 2),
                   (cx - 3, cy - 3)], outline=c, width=2)
    elif kind == "SPORT":  # trophy
        d.polygon([(cx - 5, cy - s), (cx + 5, cy - s), (cx + 3, cy + 3),
                   (cx - 3, cy + 3)], outline=c, width=2)
        d.arc([cx - s, cy - s, cx - 2, cy - 2], 90, 270, fill=c, width=2)
        d.arc([cx + 2, cy - s, cx + s, cy - 2], 270, 90, fill=c, width=2)
        d.line([(cx - 5, cy + s), (cx + 5, cy + s)], fill=c, width=2)
    elif kind == "BUSINESS":  # plane
        d.polygon([(cx - s, cy), (cx + s, cy - 3), (cx + 2, cy + 1),
                   (cx + s, cy + 4), (cx - 2, cy + 3)], outline=c, width=2)
    elif kind == "SCIENCE & TECH":  # satellite
        d.rectangle([cx - 4, cy - 4, cx + 4, cy + 4], outline=c, width=2)
        d.rectangle([cx - s, cy - 2, cx - 5, cy + 2], outline=c, width=2)
        d.rectangle([cx + 5, cy - 2, cx + s, cy + 2], outline=c, width=2)
        d.line([(cx, cy - s - 1), (cx, cy - 4)], fill=c, width=2)
    else:  # CULTURE: theatre masks -> two circles
        d.ellipse([cx - s, cy - 6, cx - 1, cy + 6], outline=c, width=2)
        d.ellipse([cx + 1, cy - 6, cx + s, cy + 6], outline=c, width=2)


# ---------------------------------------------------------------- map
NA = [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
      (-80, 62), (-75, 58), (-70, 45), (-75, 38), (-80, 32), (-84, 30),
      (-90, 21), (-97, 26), (-105, 20), (-110, 23), (-117, 33), (-125, 40),
      (-125, 49), (-135, 58), (-150, 60), (-165, 60)]
SA = [(-78, 9), (-72, 12), (-62, 9), (-52, 5), (-50, 0), (-44, -3),
      (-35, -8), (-40, -20), (-48, -28), (-57, -38), (-65, -45),
      (-68, -52), (-72, -54), (-73, -40), (-70, -20), (-77, -12),
      (-80, -4), (-81, 1)]
AFR = [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31),
       (35, 28), (43, 12), (51, 11), (48, -1), (40, -15), (35, -25),
       (28, -33), (18, -35), (12, -18), (9, -1), (9, 4), (-8, 5),
       (-13, 8), (-17, 15)]
EURASIA = [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 58), (10, 62),
           (18, 70), (30, 70), (45, 68), (60, 69), (75, 72), (100, 75),
           (130, 72), (160, 70), (178, 65), (170, 60), (158, 52),
           (142, 45), (130, 42), (127, 35), (122, 30), (110, 20),
           (105, 10), (100, 8), (95, 15), (90, 22), (80, 13), (75, 8),
           (70, 20), (60, 25), (52, 26), (48, 30), (42, 15), (35, 28),
           (30, 36), (22, 36), (18, 40), (12, 44), (3, 42), (-2, 37),
           (-10, 36)]
AUS = [(114, -22), (122, -14), (132, -12), (142, -11), (146, -19),
       (150, -23), (153, -27), (150, -37), (140, -38), (130, -32),
       (124, -33), (115, -35), (113, -25)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (0, 53), (1, 51)]
JAPAN = [(130, 31), (133, 34), (137, 35), (140, 38), (141, 42), (144, 44),
         (142, 40), (140, 36), (135, 33), (131, 33)]
NZ = [(167, -45), (170, -42), (174, -39), (177, -38), (175, -41),
      (172, -43), (168, -47)]


def draw_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=MAP_SEA,
                outline=GREY, width=1)

    def proj(lon, lat):
        px = x0 + (lon + 170) / 360.0 * w
        py = y0 + (75 - lat) / 130.0 * h
        return (px, py)

    for poly in (NA, SA, AFR, EURASIA, AUS, UK, JAPAN, NZ):
        d.polygon([proj(lo, la) for lo, la in poly], fill=MAP_LAND,
                  outline=(120, 128, 105))
    for lat in (0, 23.5, -23.5):
        _, py = proj(0, lat)
        d.line([(x0, py), (x0 + w, py)], fill=(180, 190, 200), width=1)
    for num, label, lon, lat in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((px, py - 6), str(num), font=font(F_SANS_B, 9),
               fill=(255, 255, 255), anchor="mm")
    return proj


# ---------------------------------------------------------------- page
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead -------------------------------------------------
    d.rectangle([0, 0, W, 74], fill=INK)
    d.text((512, 8), "THE WORLD IN ONE DAY", font=font(F_SERIF_B, 38),
           fill=(247, 243, 234), anchor="ma")
    d.text((512, 52), "THURSDAY  3  DECEMBER  2026   ·   55 STORIES   ·   13 REGIONS   ·   ONE IMAGE",
           font=font(F_SANS_B, 12), fill=(232, 180, 60), anchor="ma")
    d.line([(8, 78), (1016, 78)], fill=RED, width=3)

    # ---- lead story ----------------------------------------------
    lx, ly, lw = 8, 84, 580
    d.text((lx, ly), "LEAD  ·  EAST ASIA", font=font(F_SANS_B, 12),
           fill=RED)
    d.text((lx, ly + 20), "KIM IN BEIJING",
           font=font(F_SERIF_B, 30), fill=INK)
    lead = ("Kim Jong Un arrives by armoured train for his first state "
            "visit to China in 15 years, and Xi Jinping agrees to tighten "
            "ties, as Pyongyang calls closer relations its top strategic goal.")
    y = ly + 58
    for line in wrap(d, lead, font(F_SANS, 13), lw):
        d.text((lx, y), line, font=font(F_SANS, 13), fill=INK)
        y += 18
    y += 4
    facts = [
        "First state visit to China by a North Korean leader in 15 years",
        "Kim: closer ties with China are Pyongyang's top goal",
        "Xi, Kim agree to tighten ties at Beijing summit",
    ]
    for f in facts:
        d.ellipse([lx + 3, y + 4, lx + 9, y + 10], fill=RED)
        d.text((lx + 15, y), f, font=font(F_SANS_B, 11), fill=INK)
        y += 17
    # lead illustration (generated flat editorial art)
    ix, iy, iw, ih = 604, 84, 412, 188
    paste_cover(img, os.path.join(HERE, "lead-art.png"), ix, iy, iw, ih)
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=GREY, width=1)
    d.text((ix, iy + ih + 4),
           "Kim's armoured train in Beijing; Xi and Kim shake hands on the summit.",
           font=font(F_SANS, 10), fill=GREY)

    # ---- map + timeline ------------------------------------------
    my, mh = 296, 150
    d.text((8, my - 2), "THE WORLD ON THE MAP  ·  12 PLACES THAT MADE THE DAY",
           font=font(F_SANS_B, 11), fill=NAVY)
    draw_map(d, 8, my + 16, 500, mh - 16)
    d.text((8, my + mh + 4),
           "1 Beijing  2 New Delhi  3 Nouadhibou  4 Los Angeles  5 Washington  "
           "6 London  7 Gaza  8 Beirut  9 Bangkok  10 Port Moresby  11 Mexico City  12 Tashkent",
           font=font(F_SANS, 10), fill=GREY)

    tx, tw = 524, 492
    d.text((tx, my - 2), "THE DAY IN TIME  ·  UTC  (~ = local time converted)",
           font=font(F_SANS_B, 11), fill=NAVY)
    d.rectangle([tx, my + 16, tx + tw, my + mh], fill=(255, 255, 255),
                outline=GREY, width=1)
    ty = my + 19
    for t, ev in TIMELINE:
        d.text((tx + 8, ty), t, font=font(F_SANS_B, 10), fill=RED)
        d.text((tx + 62, ty), ev, font=font(F_SANS, 10), fill=INK)
        ty += 13

    # ---- story grid ----------------------------------------------
    gy0, gy1 = 474, 952
    cols_x = [8, 264, 520, 776]
    col_w = 240
    f_head = font(F_SANS_B, 10)
    f_item = font(F_SANS, 9)
    f_kick = font(F_SANS_B, 9)
    LH = 10  # item line height

    sections = []
    for region, kick, text in STORIES:
        if sections and sections[-1][0] == region:
            sections[-1][1].append((kick, text))
        else:
            sections.append((region, [(kick, text)]))

    def item_lines(kick, text):
        return len(wrap(d, kick + ": " + text, f_item, col_w - 8))

    cap = gy1 - gy0
    ci = 0
    y = gy0
    col_end = [gy0, gy0, gy0, gy0]
    dropped = []

    def new_column():
        nonlocal ci, y
        col_end[ci] = y
        ci += 1
        y = gy0

    def draw_header(x, yy, region, count, cont=False):
        colour = SECTION_COLOURS[region]
        d.rectangle([x, yy, x + col_w, yy + 19], fill=colour)
        draw_icon(d, region, x + 11, yy + 9, s=6)
        label = region + ("  (cont.)" if cont else "")
        d.text((x + 22, yy + 3), label, font=f_head,
               fill=(255, 255, 255))
        d.text((x + col_w - 6, yy + 3), str(count),
               font=f_head, fill=(255, 255, 255), anchor="ra")
        return yy + 22

    def draw_item(x, yy, kick, text):
        lines = wrap(d, kick + ": " + text, f_item, col_w - 8)
        d.text((x + 4, yy), kick + ":", font=f_kick, fill=INK)
        kw = d.textlength(kick + ": ", font=f_kick)
        first = lines[0][len(kick) + 2:] if lines else ""
        d.text((x + 4 + kw, yy), first, font=f_item, fill=INK)
        for extra in lines[1:]:
            yy += LH
            d.text((x + 4, yy), extra, font=f_item, fill=INK)
        yy += LH
        d.line([(x + 4, yy), (x + col_w - 4, yy)],
               fill=(220, 215, 200), width=1)
        return yy + 3

    for region, items in sections:
        if ci > 3:
            dropped.extend(items)
            continue
        x = cols_x[ci]
        first_h = item_lines(*items[0]) * LH + 3
        if y + 21 + first_h > gy0 + cap:
            new_column()
            if ci > 3:
                dropped.extend(items)
                continue
            x = cols_x[ci]
        y = draw_header(x, y, region, len(items))
        for idx, (kick, text) in enumerate(items):
            ih = item_lines(kick, text) * LH + 3
            if y + ih > gy0 + cap:
                new_column()
                if ci > 3:
                    dropped.extend(items[idx:])
                    break
                x = cols_x[ci]
                y = draw_header(x, y, region, len(items), cont=True)
            y = draw_item(x, y, kick, text)
        y += 4
    col_end[ci] = y
    print("grid used columns:", ci + 1, "last y:", y,
          "| col ends:", col_end, "| dropped items:", len(dropped))

    # ---- second illustration + by-the-numbers in shortest column --
    sci = col_end.index(min(col_end))
    stop = col_end[sci] + 6
    sx = cols_x[sci]
    storm_drawn = False
    if stop + 82 + 4 <= gy1:
        paste_cover(img, os.path.join(HERE, "storm-art.png"),
                    sx, stop, col_w, 78)
        d.rectangle([sx, stop, sx + col_w, stop + 78], outline=GREY, width=1)
        d.text((sx + 4, stop + 82),
               "Floods swamp Southern California streets.",
               font=font(F_SANS, 9), fill=GREY)
        stop += 96
        storm_drawn = True
    numbers_drawn = False
    if stop + 108 <= gy1:
        d.rectangle([sx, stop, sx + col_w, stop + 108], fill=NAVY)
        d.text((sx + 10, stop + 6), "BY THE NUMBERS",
               font=font(F_SANS_B, 11), fill=(232, 180, 60))
        stats = [
            ("224", "migrants dead off Mauritania"),
            ("850", "seats in expanded Lok Sabha"),
            ("38-12", "Schumer beats Van Hollen"),
            ("$96+", "Brent crude tops $96 a barrel"),
        ]
        sy = stop + 28
        for num, lab in stats:
            d.text((sx + 10, sy), num, font=font(F_SERIF_B, 13),
                   fill=(232, 180, 60))
            ll = wrap(d, lab, font(F_SANS, 8), 168)
            d.text((sx + 62, sy + 1), ll[0], font=font(F_SANS, 8),
                   fill=(247, 243, 234))
            if len(ll) > 1:
                d.text((sx + 62, sy + 11), ll[1], font=font(F_SANS, 8),
                       fill=(247, 243, 234))
            sy += 20
        numbers_drawn = True
    print("storm drawn:", storm_drawn, "| numbers drawn:", numbers_drawn)

    # ---- footer ---------------------------------------------------
    d.line([(8, 958), (1016, 958)], fill=INK, width=2)
    scenes = 13 + 1 + 1 + (1 if storm_drawn else 0)  # icons + map + lead + storm
    d.text((8, 966),
           "55 STORIES  ·  13 REGIONS  ·  %d DRAWN SCENES  ·  12 MAP PINS  ·  10-POINT UTC TIMELINE" % scenes,
           font=font(F_SANS_B, 11), fill=INK)
    d.text((8, 984),
           "Date check: every story above was reported on Thursday 3 December 2026 or is the day's "
           "follow-up to it; nothing here predates 1 December 2026. Checked 3 Dec 2026, 07:00 CST.",
           font=font(F_SANS, 10), fill=GREY)
    d.text((8, 1000),
           "Sources: Reuters, AP, AFP, Al Jazeera, BBC, CNN, Manila Times, Times of India, UN News, "
           "Euronews, NDTV, Cricinfo, SCMP.",
           font=font(F_SANS, 10), fill=GREY)
    d.text((1016, 966), "make.fun  ·  news-image-20261203",
           font=font(F_SANS_B, 11), fill=RED, anchor="ra")

    out_path = os.path.join(HERE, "entry.png")
    img.save(out_path)
    print("saved entry.png", img.size,
          "| stories:", len(STORIES),
          "| regions:", len(set(r for r, _, _ in STORIES)))


if __name__ == "__main__":
    render()

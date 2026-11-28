"""Draws entry.png: a one-page broadsheet of world news for Friday 27 November 2026.

Needs Pillow and the Noto fonts (build-time only; main.py just copies the PNG).
Run: python3 build.py  -> writes entry.png beside this file.
"""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NOTO = "/usr/share/fonts/truetype/noto/"
INK, PAPER, RULE, GREY = (22, 22, 26), (250, 247, 240), (60, 60, 64), (88, 88, 94)
RED, BLUE, GREEN, AMBER, PURPLE, TEAL = (176, 28, 36), (24, 70, 140), (30, 110, 60), (170, 100, 0), (100, 50, 130), (0, 105, 115)


def font(name, size):
    return ImageFont.truetype(NOTO + name + ".ttf", size)


# (kicker, colour, headline, body, big number, number caption)
HEROES = [
    ("EUROPE", BLUE, "EU summit collapses without a budget deal",
     "Leaders quit Brussels after almost 14 hours with no deal on the 2028-34 budget "
     "and no deal on a €45bn loan for Ukraine. Day two cancelled; talks resume in December.",
     "€45bn", "Ukraine loan stalled"),
    ("GULF / IRAN WAR", RED, "Kuwait summons Iran's envoy after deadly drone strike",
     "Protest note follows the attack that killed two Italians; Iran denies a role. "
     "Iran's Guards claim a tanker hit a mine in Hormuz (not independently confirmed).",
     "2", "Italians killed in Kuwait"),
    ("FRANCE", PURPLE, "France slips into recession, statistics office says",
     "INSEE cuts third-quarter GDP to -0.2% and revises the second quarter to a slight fall. "
     "Deficit rises to 5.6% of GDP.",
     "-0.2%", "Q3 GDP (revised)"),
    ("NEW ZEALAND", GREEN, "Final count leaves Luxon's coalition one seat short",
     "Special votes cost National two seats: the coalition holds 65 of 130."
     " The centrist Opportunity Party, with 7 seats, becomes kingmaker.",
     "65/130", "seats for the coalition"),
]

NUMBERS = [
    ("155", "Russian drones fired at Ukraine overnight"),
    ("114.81", "Malinin's world-record short program"),
    ("+1.6%", "S&P 500 in short Black Friday session"),
    ("+20.1%", "China's October industrial profits"),
    ("12", "Norse Atlantic jets recalled by lessors"),
    ("14", "miners missing as Indonesia ends search"),
]

# (kicker, colour, headline, one-line detail)
GRID = [
    ("UKRAINE", BLUE, "Russia fires 155 drones; deaths in Chernihiv, Zhytomyr", "Zelensky warns of new missile strike"),
    ("RUSSIA", BLUE, "Ukrainian drones kill two in Kursk and Bryansk", "Moscow says it downed 318 drones"),
    ("ESTONIA", BLUE, "Queues at Narva before Russia road border shuts", "All 5 road crossings shut 1 December"),
    ("SERBIA", BLUE, "Students name chemist Saičić for president", "Vote set for 27 December"),
    ("PAKISTAN", RED, "Pakistan hosts Saudi-Turkish defence pact talks", "Erdoğan ratifies the Mecca pact"),
    ("GULF OF OMAN", RED, "US says it disabled ship running Iran blockade", "Crew of Pacific Archer unhurt"),
    ("GAZA", RED, "Israel says it hit Hamas arms depots despite truce", "Deaths reported in separate strikes"),
    ("SUDAN", AMBER, "AU notes Ethiopia's offer to host Sudan talks", "Khartoum has rejected the proposal"),
    ("SOUTH AFRICA", AMBER, "Top court dismisses challenges to NHI health law", "Western Cape loses 6-5 ruling"),
    ("MEXICO", TEAL, "Mexico files complaint over US DEA tip line", "Sheinbaum calls it interference"),
    ("NORWAY", TEAL, "Norse Atlantic Airways files for bankruptcy", "All flights cancelled"),
    ("WALL STREET", TEAL, "S&P 500 gains 1.6% in Black Friday rally", "AI and chip stocks lead the gains"),
    ("CHINA", GREEN, "Li Qiang wants 'national team' to steady stocks", "Industrial profits up 20.1% in October"),
    ("CHINA", GREEN, "Ex-Guangxi chief Lan Tianli gets suspended death", "Sentenced for bribery, Xinhua reports"),
    ("JAPAN", GREEN, "Upper house rejects censure of minister Seki", "Relief for PM Takaichi's government"),
    ("SOUTH KOREA", GREEN, "School workers strike, disrupting school meals", "Some schools hand out bread and milk"),
    ("INDONESIA", GREEN, "Search ends for 14 miners in flooded gold mine", "13 dead at illegal mine in Bogor"),
    ("INDIA", GREEN, "Delhi hosts Indian Ocean Rim ministers' meeting", "Jaishankar chairs 23-nation forum"),
    ("BANGLADESH", GREEN, "BNP and Awami League clash; at least 20 hurt", "Police use rubber bullets, tear gas"),
    ("SPORT", PURPLE, "Malinin sets short program world record: 114.81", "Tops Nathan Chen's 113.97 in Tokyo"),
]
assert len(HEROES) + len(GRID) == 24
# catch joined sentences like "130.The" from adjacent string literals
assert not re.search(r"[.;:,][A-Za-z]", repr(HEROES + NUMBERS + GRID))


def wrap(d, text, f, width):
    lines, line = [], ""
    for word in text.split():
        test = (line + " " + word).strip()
        if d.textlength(test, font=f) <= width:
            line = test
        else:
            lines.append(line)
            line = word
    lines.append(line)
    return lines


def block(d, xy, text, f, width, fill, gap, max_lines):
    x, y = xy
    lines = wrap(d, text, f, width)
    assert len(lines) <= max_lines, f"overflow: {text!r} -> {lines}"
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += f.size + gap
    return y


def main():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    M = 16

    # Masthead
    mast = font("NotoSerif-Black", 50)
    d.text((W // 2, 8), "THE WORLD IN ONE PAGE", font=mast, fill=INK, anchor="ma")
    d.line((M, 72, W - M, 72), fill=INK, width=3)
    sub = font("NotoSans-Bold", 19)
    d.text((M, 78), "FRIDAY 27 NOVEMBER 2026", font=sub, fill=RED)
    d.text((W - M, 78), "24 stories", font=sub, fill=INK, anchor="ra")
    d.text((W // 2, 80), "World news of the day, as reported", font=font("NotoSerif-Medium", 16), fill=GREY, anchor="ma")
    d.line((M, 104, W - M, 104), fill=INK, width=1)

    # Hero panels
    top, hh, cw = 112, 294, (W - 2 * M - 3 * 12) // 4
    kf, hf, bf = font("NotoSans-CondensedBlack", 15), font("NotoSerif-CondensedBold", 23), font("NotoSans-SemiCondensed", 16)
    nf, cf = font("NotoSans-CondensedBlack", 34), font("NotoSans-CondensedSemiBold", 13)
    for i, (kick, col, head, body, num, cap) in enumerate(HEROES):
        x = M + i * (cw + 12)
        d.rectangle((x, top, x + cw, top + 24), fill=col)
        d.text((x + 8, top + 3), kick, font=kf, fill=PAPER)
        y = block(d, (x + 4, top + 32), head, hf, cw - 8, INK, 2, 3)
        yb = block(d, (x + 4, y + 6), body, bf, cw - 8, GREY, 3, 8)
        assert yb <= top + hh - 58, f"hero body overlaps number: {head!r}"
        d.line((x + 4, top + hh - 54, x + cw - 4, top + hh - 54), fill=col, width=2)
        d.text((x + 4, top + hh - 50), num, font=nf, fill=col)
        d.text((x + cw - 4, top + hh - 10), cap, font=cf, fill=INK, anchor="rs")
        if i:
            d.line((x - 6, top, x - 6, top + hh), fill=RULE, width=1)

    # The day in numbers
    by = top + hh + 10
    bh = 90
    d.rectangle((M, by, W - M, by + bh), fill=INK)
    d.text((M + 12, by + 8), "THE DAY IN NUMBERS", font=font("NotoSans-CondensedBlack", 16), fill=(255, 210, 90))
    nw = (W - 2 * M - 24) / len(NUMBERS)
    nnf, ncf = font("NotoSans-CondensedBlack", 27), font("NotoSans-SemiCondensed", 12)
    for i, (n, c) in enumerate(NUMBERS):
        x = M + 12 + i * nw
        d.text((x, by + 24), n, font=nnf, fill=PAPER)
        block(d, (x, by + 60), c, ncf, nw - 10, (215, 215, 215), 0, 2)

    # Grid: 4 columns x 5 rows
    gy = by + bh + 10
    rows, cols = 5, 4
    rh = (H - 26 - gy) // rows
    gk, gh, gd = font("NotoSans-CondensedBlack", 12), font("NotoSerif-CondensedBold", 16), font("NotoSans-SemiCondensed", 13)
    for j, (kick, col, head, det) in enumerate(GRID):
        r, c = divmod(j, cols)
        x, y = M + c * (cw + 12), gy + r * rh
        d.rectangle((x, y + 4, x + 4, y + 18), fill=col)
        d.text((x + 9, y + 3), kick, font=gk, fill=col)
        yy = block(d, (x, y + 20), head, gh, cw - 4, INK, 1, 2)
        block(d, (x, yy + 3), det, gd, cw - 4, GREY, 1, 1)
        if r:
            d.line((x, y, x + cw, y), fill=(190, 186, 178), width=1)

    d.line((M, H - 22, W - M, H - 22), fill=INK, width=1)
    d.text((W // 2, H - 18), "Sources: Reuters, AP, AFP, Euronews, Al Jazeera, CNBC, Bloomberg, INSEE, RNZ, BBC, Xinhua. "
           "Claims are attributed where unconfirmed.", font=font("NotoSans-SemiCondensed", 11), fill=GREY, anchor="ma")

    out = Path(__file__).with_name("entry.png")
    im.save(out, optimize=True)
    assert out.stat().st_size <= 1048576
    print(out, out.stat().st_size)


if __name__ == "__main__":
    main()

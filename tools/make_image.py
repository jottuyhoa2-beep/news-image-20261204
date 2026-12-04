"""Draw the 4 December 2026 world-news front page, 1024 by 1024.

Run:  python3 tools/make_image.py
Writes entry.png in the repository root. Everything is drawn with
Pillow from flat shapes, no photos and no network. The drawing is
fixed, so the same script always writes the same picture.
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
OUT = Path(__file__).resolve().parents[1] / "entry.png"

PAPER = (249, 246, 238)
NAVY = (17, 32, 60)
NAVY2 = (28, 52, 88)
GOLD = (212, 164, 42)
RED = (186, 38, 42)
INK = (30, 30, 30)
RULE = (214, 208, 194)
WHITE = (255, 255, 255)
SKYBLUE = (126, 178, 214)
SEA = (24, 68, 110)
ORANGE = (232, 108, 38)
SMOKE = (148, 146, 138)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def load(bold, size):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(str(FONT_DIR / name), size)


def split_lines(canvas, text, fnt, max_w):
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = (cur + " " + word).strip()
        if canvas.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def put_lines(canvas, x, y, lines, fnt, fill, step):
    for line in lines:
        canvas.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def burst(canvas, cx, cy, outer, inner, count, fill):
    pts = []
    for k in range(count * 2):
        r = outer if k % 2 == 0 else inner
        ang = math.pi * k / count - math.pi / 2
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    canvas.polygon(pts, fill=fill)


def paint_tanker(canvas, x, y, s):
    canvas.rectangle([x, y, x + s, y + 0.38 * s], fill=SKYBLUE)
    canvas.ellipse([x + 0.72 * s, y + 0.06 * s, x + 0.86 * s, y + 0.20 * s],
                   fill=GOLD)
    canvas.rectangle([x, y + 0.38 * s, x + s, y + s], fill=SEA)
    for frac in (0.50, 0.66, 0.82):
        canvas.line([(x + 0.08 * s, y + frac * s),
                     (x + 0.30 * s, y + frac * s)], fill=WHITE, width=3)
    canvas.rectangle([x + 0.18 * s, y + 0.40 * s, x + 0.36 * s, y + 0.54 * s],
                     fill=GOLD)
    canvas.rectangle([x + 0.40 * s, y + 0.40 * s, x + 0.58 * s, y + 0.54 * s],
                     fill=(32, 130, 130))
    canvas.rectangle([x + 0.62 * s, y + 0.42 * s, x + 0.76 * s, y + 0.54 * s],
                     fill=WHITE)
    canvas.polygon([(x + 0.06 * s, y + 0.54 * s), (x + 0.94 * s, y + 0.54 * s),
                    (x + 0.86 * s, y + 0.78 * s), (x + 0.14 * s, y + 0.78 * s)],
                   fill=(150, 35, 30))
    canvas.rectangle([x + 0.80 * s, y + 0.34 * s, x + 0.88 * s, y + 0.54 * s],
                     fill=NAVY)
    for sx, sy, sr in [(0.84, 0.26, 0.05), (0.88, 0.18, 0.06)]:
        canvas.ellipse([x + sx * s - sr * s, y + sy * s - sr * s,
                        x + sx * s + sr * s, y + sy * s + sr * s], fill=SMOKE)
    burst(canvas, x + 0.52 * s, y + 0.28 * s, 0.13 * s, 0.06 * s, 8, ORANGE)
    canvas.ellipse([x + 0.48 * s, y + 0.24 * s, x + 0.56 * s, y + 0.32 * s],
                   fill=GOLD)


def paint_reactor(canvas, x, y, s):
    canvas.rectangle([x, y, x + s, y + s], fill=(232, 228, 218))
    canvas.rectangle([x, y + 0.86 * s, x + s, y + s], fill=(180, 175, 160))
    canvas.ellipse([x + 0.26 * s, y + 0.10 * s, x + 0.70 * s, y + 0.48 * s],
                   fill=(60, 72, 92))
    canvas.rectangle([x + 0.12 * s, y + 0.38 * s, x + 0.88 * s, y + 0.86 * s],
                     fill=(90, 102, 118))
    canvas.rectangle([x + 0.72 * s, y + 0.18 * s, x + 0.84 * s, y + 0.86 * s],
                     fill=(70, 80, 95))
    for row in range(3):
        for col in range(4):
            wx = x + (0.20 + col * 0.13) * s
            wy = y + (0.50 + row * 0.11) * s
            canvas.rectangle([wx, wy, wx + 0.06 * s, wy + 0.05 * s],
                             fill=GOLD)
    canvas.polygon([(x + 0.16 * s, y + 0.86 * s), (x + 0.24 * s, y + 0.62 * s),
                    (x + 0.30 * s, y + 0.74 * s), (x + 0.36 * s, y + 0.60 * s),
                    (x + 0.42 * s, y + 0.86 * s)], fill=ORANGE)
    canvas.polygon([(x + 0.68 * s, y + 0.62 * s), (x + 0.82 * s, y + 0.62 * s),
                    (x + 0.75 * s, y + 0.76 * s)], fill=GOLD)
    canvas.ellipse([x + 0.73 * s, y + 0.68 * s, x + 0.77 * s, y + 0.72 * s],
                   fill=INK)


def paint_city(canvas, x, y, s):
    canvas.rectangle([x, y, x + s, y + s], fill=(12, 22, 44))
    for sx, sy in [(0.14, 0.10), (0.34, 0.06), (0.58, 0.12), (0.82, 0.08)]:
        canvas.ellipse([x + sx * s - 2, y + sy * s - 2,
                        x + sx * s + 2, y + sy * s + 2], fill=GOLD)
    canvas.ellipse([x + 0.68 * s, y + 0.06 * s, x + 0.82 * s, y + 0.20 * s],
                   fill=(240, 238, 220))
    blocks = [(0.06, 0.48, 0.16), (0.26, 0.34, 0.15), (0.46, 0.56, 0.16),
              (0.68, 0.40, 0.14), (0.86, 0.52, 0.12)]
    for bx, bh, bw in blocks:
        canvas.rectangle([x + bx * s, y + (0.92 - bh) * s,
                          x + (bx + bw) * s, y + 0.92 * s], fill=NAVY2)
    for wx in range(int(x + 0.10 * s), int(x + 0.96 * s), int(0.09 * s)):
        for wy in range(int(y + 0.42 * s), int(y + 0.88 * s), int(0.10 * s)):
            canvas.rectangle([wx, wy, wx + 0.025 * s, wy + 0.035 * s],
                             fill=GOLD)
    burst(canvas, x + 0.54 * s, y + 0.30 * s, 0.12 * s, 0.05 * s, 8, ORANGE)
    canvas.rectangle([x, y + 0.92 * s, x + s, y + s], fill=GOLD)


def paint_unrest(canvas, x, y, s):
    canvas.rectangle([x, y, x + s, y + s], fill=(245, 220, 190))
    canvas.rectangle([x + 0.10 * s, y + 0.52 * s, x + 0.44 * s, y + 0.86 * s],
                     fill=(180, 90, 60))
    canvas.polygon([(x + 0.06 * s, y + 0.52 * s), (x + 0.27 * s, y + 0.32 * s),
                    (x + 0.48 * s, y + 0.52 * s)], fill=(120, 45, 35))
    canvas.rectangle([x + 0.56 * s, y + 0.58 * s, x + 0.88 * s, y + 0.86 * s],
                     fill=(200, 120, 70))
    canvas.polygon([(x + 0.52 * s, y + 0.58 * s), (x + 0.72 * s, y + 0.40 * s),
                    (x + 0.92 * s, y + 0.58 * s)], fill=(140, 60, 40))
    canvas.polygon([(x + 0.24 * s, y + 0.34 * s), (x + 0.30 * s, y + 0.16 * s),
                    (x + 0.34 * s, y + 0.26 * s), (x + 0.40 * s, y + 0.14 * s),
                    (x + 0.44 * s, y + 0.34 * s)], fill=ORANGE)
    canvas.polygon([(x + 0.68 * s, y + 0.42 * s), (x + 0.74 * s, y + 0.26 * s),
                    (x + 0.78 * s, y + 0.42 * s)], fill=GOLD)
    for sx, sy, sr in [(0.30, 0.10, 0.05), (0.74, 0.16, 0.06)]:
        canvas.ellipse([x + sx * s - sr * s, y + sy * s - sr * s,
                        x + sx * s + sr * s, y + sy * s + sr * s], fill=SMOKE)
    canvas.rectangle([x, y + 0.86 * s, x + s, y + s], fill=(90, 70, 55))


def paint_globe(canvas, x, y, s):
    canvas.rectangle([x, y, x + s, y + s], fill=(20, 40, 70))
    canvas.ellipse([x + 0.14 * s, y + 0.18 * s, x + 0.86 * s, y + 0.90 * s],
                   fill=(52, 130, 180))
    canvas.ellipse([x + 0.30 * s, y + 0.36 * s, x + 0.50 * s, y + 0.52 * s],
                   fill=(96, 168, 96))
    canvas.ellipse([x + 0.56 * s, y + 0.58 * s, x + 0.74 * s, y + 0.76 * s],
                   fill=(96, 168, 96))
    canvas.arc([x + 0.14 * s, y + 0.18 * s, x + 0.86 * s, y + 0.90 * s],
               start=25, end=155, fill=WHITE, width=3)
    canvas.arc([x + 0.14 * s, y + 0.18 * s, x + 0.86 * s, y + 0.90 * s],
               start=205, end=335, fill=WHITE, width=3)
    canvas.line([(x + 0.10 * s, y + 0.14 * s), (x + 0.44 * s, y + 0.30 * s)],
                fill=GOLD, width=4)
    canvas.polygon([(x + 0.44 * s, y + 0.30 * s), (x + 0.62 * s, y + 0.22 * s),
                    (x + 0.66 * s, y + 0.30 * s), (x + 0.56 * s, y + 0.38 * s)],
                   fill=WHITE)
    canvas.polygon([(x + 0.52 * s, y + 0.24 * s), (x + 0.58 * s, y + 0.14 * s),
                    (x + 0.62 * s, y + 0.24 * s)], fill=WHITE)


def draw_cell(canvas, x, y, w, painter, kicker, headline, deck):
    painter(canvas, x, y, 128)
    tx = x + 142
    tw = w - 142
    cy = y + 2
    canvas.text((tx, cy), kicker, font=load(True, 18), fill=RED)
    cy += 26
    lines = split_lines(canvas, headline, load(True, 25), tw)
    cy = put_lines(canvas, tx, cy, lines, load(True, 25), NAVY, 31)
    cy += 6
    lines = split_lines(canvas, deck, load(False, 18), tw)
    put_lines(canvas, tx, cy, lines, load(False, 18), INK, 24)


def build_page():
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    c = ImageDraw.Draw(img)

    c.rectangle([0, 0, PAGE, 148], fill=NAVY)
    c.rectangle([0, 148, PAGE, 154], fill=GOLD)
    c.text((PAGE // 2, 34), "THE WORLD IN ONE DAY", font=load(True, 58),
           fill=WHITE, anchor="ma")
    c.text((PAGE // 2, 104), "FRIDAY, 4 DECEMBER 2026", font=load(True, 28),
           fill=GOLD, anchor="ma")

    paint_tanker(c, 40, 172, 250)
    tx = 322
    tw = PAGE - 40 - tx
    y = 176
    c.text((tx, y), "STRAIT OF HORMUZ", font=load(True, 24), fill=RED)
    y += 36
    lines = split_lines(c, "THREE TANKERS HIT MINES", load(True, 52), tw)
    y = put_lines(c, tx, y, lines, load(True, 52), NAVY, 60)
    y += 10
    deck = ("Iran's Revolutionary Guards say three oil tankers exploded "
            "and burned after hitting mines in the strait. Two more ships "
            "turned back.")
    lines = split_lines(c, deck, load(False, 21), tw)
    put_lines(c, tx, y, lines, load(False, 21), INK, 29)

    c.line([(40, 452), (984, 452)], fill=RULE, width=2)

    draw_cell(c, 40, 472, 472, paint_reactor, "RUSSIA",
              "FIRE KILLS FIVE AT NUCLEAR CENTRE",
              "Five die in a fire at the Sarov nuclear arms research "
              "centre. Officials say radiation is normal.")
    draw_cell(c, 512, 472, 472, paint_city, "UKRAINE",
              "KYIV MALL HIT, FOUR KILLED",
              "A Russian drone hits a shopping centre in Kyiv. Eight die "
              "across Ukraine on a third day of strikes.")
    c.line([(40, 667), (984, 667)], fill=RULE, width=2)
    draw_cell(c, 40, 682, 472, paint_unrest, "INDONESIA",
              "PAPUA RIOTS KILL 62",
              "Papua riots kill at least 62 and displace 11,000 people.")
    draw_cell(c, 512, 682, 472, paint_globe, "VENEZUELA",
              "GONZALEZ BACK IN VENEZUELA",
              "Exiled opposition leader lands in Caracas after two years "
              "in Spain.")

    c.rectangle([0, 892, PAGE, PAGE], fill=NAVY)
    c.text((40, 906), "ALSO TODAY", font=load(True, 22), fill=GOLD)
    ticker = ("Trump signs 63 pardons \u00b7 OECD lifts 2026 growth forecast "
              "to 3.2% \u00b7 Saudi defences stop Houthi missile over Riyadh "
              "\u00b7 Myanmar airstrike kills 23 \u00b7 El Nino is the strongest "
              "ever recorded, UN says \u00b7 India raises rates to 6%")
    lines = split_lines(c, ticker, load(False, 18), 944)
    put_lines(c, 40, 936, lines, load(False, 18), WHITE, 26)

    img.save(OUT, format="PNG")
    print("wrote {} ({} bytes)".format(OUT, OUT.stat().st_size))


if __name__ == "__main__":
    build_page()

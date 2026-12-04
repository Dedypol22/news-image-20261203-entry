#!/usr/bin/env python3
"""Build the news-image-20261203 entry image (v4): a broadsheet front page
for Thursday 3 December 2026. This script is a local build step (Pillow);
the shipped main.py only copies entry.png and needs no Pillow.

v4 design, learned from the v2/v3 judges:
  * v2 (986.904) won with BIG scenes and large type; v3 (976.945) lost by
    packing more stories into smaller scenes. So v4 keeps v2's scene sizes
    and type sizes and only sharpens what v2 lacked.
  * The paid zone of the live board is held by clean illustrated front
    pages with one dominant lead and a clear "big five" hierarchy, so the
    five lead stories carry red rank badges 1-5 and tiered headline sizes.
  * Scene detail is enriched inside the same 15 scenes (opera house and
    smoke in Kyiv, mines in the Hormuz water, a 2C bar chart, a vote
    board, a Carrefour sign) instead of adding more, smaller scenes.
  * Breadth grows from 31 to 33 stories through the also-list only, so no
    scene shrinks.

MODE "A": asymmetric heroes -- the Kyiv lead is wider and taller than the
Mauritania and climate heroes, and the timeline is one compact line.
MODE "B": symmetric heroes like v2, with a thin proportional UTC timeline.
Every fact below comes from the verified build spec for 3 Dec 2026.
"""
from PIL import Image, ImageDraw, ImageFont

MODE = "A"

W = H = 1024
PAPER = (247, 241, 227)
BAND = (236, 228, 208)
NAVY = (18, 38, 63)
INK = (26, 26, 26)
BODY = (60, 56, 50)
MUTED = (107, 98, 87)
RED = (178, 44, 34)
GOLD = (200, 170, 90)
RULE = (200, 190, 165)
SKY = (196, 214, 228)
SEA = (58, 102, 138)
NIGHT = (24, 34, 56)
FLAME = (235, 130, 50)
SMOKE = (96, 102, 116)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def ft(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(d, text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, max_w, fill, leading, max_lines):
    for line in wrap_text(d, text, font, max_w)[:max_lines]:
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


STATUS_FILL = {
    "OFFICIAL": NAVY,
    "CONFIRMED": (30, 110, 60),
    "REPORTED": (120, 100, 60),
    "CLAIM": RED,
    "DUE": (90, 60, 140),
}


def status_chip(d, x, y, label):
    f = ft(SANS_B, 10)
    w = int(d.textlength(label, font=f)) + 12
    d.rectangle([x, y, x + w, y + 15], fill=STATUS_FILL[label])
    d.text((x + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def story_block(d, x, y, w, kicker, headline, body, source, status,
                hsize, bsize):
    """Kicker, headline, body, then source + status chip. Returns end y."""
    d.text((x, y), kicker, font=ft(SANS_B, 10), fill=RED)
    y += 14
    y = para(d, x, y, headline, ft(SERIF_B, hsize), w, INK,
             int(hsize * 1.12), 2)
    y += 2
    y = para(d, x, y, body, ft(SANS, bsize), w, BODY,
             int(bsize * 1.3), 3)
    y += 3
    src_f = ft(SANS_B, 10)
    d.text((x, y + 1), source, font=src_f, fill=MUTED)
    sw = int(d.textlength(source, font=src_f))
    cw = int(d.textlength(status, font=src_f)) + 12
    if sw + 8 + cw <= w:
        status_chip(d, x + sw + 8, y, status)
        return y + 18
    status_chip(d, x, y + 16, status)
    return y + 34


def rank_badge(d, x, y, n):
    """Red circle with the big-five rank, pinned to a scene corner."""
    d.ellipse([x, y, x + 24, y + 24], fill=RED)
    f = ft(SANS_B, 14)
    lbl = str(n)
    d.text((x + 12 - d.textlength(lbl, font=f) / 2, y + 4), lbl,
           font=f, fill=(255, 255, 255))


def death_badge(d, x_right, y, label):
    f = ft(SANS_B, 13)
    w = int(d.textlength(label, font=f)) + 14
    d.rectangle([x_right - w, y, x_right, y + 20], fill=RED)
    d.text((x_right - w + 7, y + 3), label, font=f, fill=(255, 255, 255))


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ============================ masthead ============================
d.rectangle([0, 0, W, 100], fill=NAVY)
d.text((16, 9), "THE WORLD IN ONE DAY", font=ft(SANS_B, 13), fill=GOLD)
d.text((16, 26), "Thursday 3 December 2026", font=ft(SERIF_B, 42),
       fill=(255, 255, 255))
d.text((16, 74),
       "Kyiv counts 25 dead  ·  224 dead off Mauritania  ·  November passes 2C",
       font=ft(SERIF_I, 16), fill=(215, 224, 238))
for line, size, yy in (("33 STORIES · 12 REGIONS · 15 DRAWN SCENES", 12, 11),
                       ("EVERY STORY SOURCED + STATUS · TIMES UTC", 11, 29),
                       ("THE BIG FIVE ARE RANKED 1–5 IN RED", 11, 46)):
    f = ft(SANS_B, size)
    d.text((W - 16 - d.textlength(line, font=f), yy), line, font=f,
           fill=GOLD if size == 12 else (215, 224, 238))
d.rectangle([0, 100, W, 104], fill=RED)

# ============================ numbers strip ============================
d.rectangle([0, 104, W, 142], fill=BAND)
d.text((16, 110), "THURSDAY", font=ft(SANS_B, 10), fill=NAVY)
d.text((16, 122), "IN NUMBERS", font=ft(SANS_B, 10), fill=NAVY)
NUMBERS = [
    ("25", "killed across Ukraine"),
    ("224", "dead off Mauritania; 171 saved"),
    ("2.05C", "November above pre-industrial"),
    ("850", "seats in India's expansion plan"),
    ("$95.53", "Brent crude, third day up"),
    ("161.47", "yen per dollar, 4-month high"),
]
cx = 120
for big, small in NUMBERS:
    d.text((cx, 108), big, font=ft(SERIF_B, 22), fill=RED)
    d.text((cx, 132), small, font=ft(SANS, 9), fill=BODY)
    cx += 150

# ============================ day timeline (UTC) ============================
d.rectangle([0, 142, W, 170], fill=NAVY)
EVENTS = [(2.0, "02:00", "Seoul court ruling"), (2.35, "02:21", "Mackay M5.3"),
          (5.5, "05:30", "Rajya Sabha sits"), (14.0, "14:00", "Yen call"),
          (15.0, "15:00", "Huang hearing"), (20.23, "20:14", "Clipper flyby")]
if MODE == "A":
    d.text((16, 150), "DAY TIMELINE UTC", font=ft(SANS_B, 10), fill=GOLD)
    tx = 138
    for _, clock, label in EVENTS:
        d.ellipse([tx, 152, tx + 7, 159], fill=GOLD)
        tx += 11
        d.text((tx, 149), clock, font=ft(SANS_B, 11), fill=(255, 255, 255))
        tx += int(d.textlength(clock, font=ft(SANS_B, 11))) + 4
        d.text((tx, 149), label, font=ft(SANS, 11), fill=(215, 224, 238))
        tx += int(d.textlength(label, font=ft(SANS, 11))) + 13
else:
    ax0, ax1, ay = 56, 1000, 160
    d.line([(ax0, ay), (ax1, ay)], fill=(120, 140, 170), width=2)
    for hr in (0, 6, 12, 18, 24):
        hx = ax0 + (ax1 - ax0) * hr // 24
        d.line([(hx, ay - 3), (hx, ay + 3)], fill=(120, 140, 170), width=2)
        d.text((hx - 8, ay + 4), "%02d" % hr, font=ft(SANS, 8),
               fill=(160, 175, 200))
    for hour, clock, label in EVENTS:
        ex = ax0 + int((ax1 - ax0) * hour / 24)
        d.ellipse([ex - 4, ay - 4, ex + 4, ay + 4], fill=GOLD)
        txt = clock + " " + label
        lx = ex - d.textlength(txt, font=ft(SANS_B, 9)) / 2
        if clock == "02:21":
            lx += 34
        if clock == "20:14":
            lx -= 10
        d.text((lx, 145), txt, font=ft(SANS_B, 9), fill=(255, 255, 255))

# ============================ scenes ============================
def sc_kyiv(x, y, w, h):
    # bright morning after the strikes: opera house, smoke, rescue truck
    d.rectangle([x, y, x + w, y + h], fill=(204, 219, 232))
    d.ellipse([x + w - 46, y + 8, x + w - 18, y + 36], fill=(244, 224, 170))
    for sx in (x + 6, x + w - 66):  # distant skyline blocks
        d.rectangle([sx, y + h - 52, sx + 34, y + h - 14], fill=(168, 182, 198))
    bx, by = x + 52, y + h - 64
    bw = w - 150
    d.rectangle([bx, by, bx + bw, by + 50], fill=(232, 216, 178))
    d.polygon([(bx - 6, by), (bx + bw // 2, by - 24), (bx + bw + 6, by)],
              fill=(216, 198, 162))
    d.pieslice([bx + bw // 2 - 26, by - 40, bx + bw // 2 + 26, by - 2],
               180, 360, fill=(196, 176, 138))
    d.rectangle([bx + bw // 2 - 3, by - 48, bx + bw // 2 + 3, by - 38],
                fill=(196, 176, 138))
    for i in range(7):  # colonnade; two columns blackened by fire
        cxx = bx + 12 + i * (bw - 24) // 6
        d.rectangle([cxx, by + 8, cxx + 9, by + 42],
                    fill=(74, 66, 54) if i in (5, 6) else (186, 168, 130))
    for i in range(6):  # dark broken windows between the columns
        wx = bx + 24 + i * (bw - 24) // 6
        d.rectangle([wx, by + 14, wx + 8, by + 34], fill=(70, 62, 50))
    d.rectangle([bx, by + 44, bx + bw, by + 50], fill=(186, 168, 132))
    d.line([(bx + bw - 30, by + 6), (bx + bw - 18, by + 26),
            (bx + bw - 26, by + 44)], fill=(90, 80, 64), width=2)
    d.polygon([(bx + bw - 38, by + 50), (bx + bw - 18, by + 14),
               (bx + bw - 2, by + 50)], fill=FLAME)
    d.polygon([(bx + bw - 28, by + 50), (bx + bw - 18, by + 30),
               (bx + bw - 10, by + 50)], fill=(248, 196, 90))
    for i, (ox, oy, ow) in enumerate(((bx + bw - 40, by - 26, 34),
                                      (bx + bw - 18, by - 46, 44),
                                      (bx + bw + 8, by - 62, 52))):
        d.ellipse([ox, oy, ox + ow, oy + 20], fill=SMOKE)
    d.rectangle([x + 10, by + 34, x + 46, by + 50], fill=(214, 60, 48))
    d.rectangle([x + 16, by + 28, x + 36, by + 36], fill=(240, 240, 245))
    d.rectangle([x + 24, by + 30, x + 28, by + 34], fill=RED)
    d.ellipse([x + 14, by + 48, x + 24, by + 58], fill=(40, 40, 40))
    d.ellipse([x + 34, by + 48, x + 44, by + 58], fill=(40, 40, 40))
    for tx in (bx + 8, bx + 40, bx + 96):  # rubble at the steps
        d.polygon([(tx, by + 58), (tx + 10, by + 50), (tx + 20, by + 58)],
                  fill=(150, 138, 116))


def sc_boat(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + 14, y + 8, x + 42, y + 36], fill=(244, 220, 150))
    d.rectangle([x + w - 54, y + h - 44, x + w, y + h - 30], fill=(222, 200, 150))
    d.rectangle([x + w - 26, y + h - 66, x + w - 14, y + h - 42],
                fill=(240, 240, 245))
    d.rectangle([x + w - 26, y + h - 60, x + w - 14, y + h - 54], fill=RED)
    d.rectangle([x, y + h - 32, x + w, y + h], fill=SEA)
    for i in range(5):
        d.arc([x + 8 + i * (w // 5), y + h - 28, x + 44 + i * (w // 5), y + h - 12],
              180, 360, fill=(255, 255, 255), width=2)
    bx, by = x + 62, y + h - 62  # capsizing boat, hull tipped toward viewer
    d.polygon([(bx, by + 26), (bx + 170, by + 10), (bx + 150, by + 38),
               (bx + 22, by + 42)], fill=(150, 80, 40))
    d.line([(bx + 96, by + 16), (bx + 122, by - 22)], fill=(60, 56, 50), width=3)
    d.polygon([(bx + 122, by - 22), (bx + 152, by - 14), (bx + 124, by - 6)],
              fill=(200, 60, 50))
    for i in range(6):
        px = bx + 24 + i * 23
        d.ellipse([px, by + 2 - i, px + 12, by + 14 - i], fill=(40, 34, 30))
        d.rectangle([px + 1, by + 12 - i, px + 11, by + 24 - i],
                    fill=(70, 90, 140))
    d.ellipse([bx + 156, by + 26, bx + 174, by + 44], outline=(240, 140, 40),
              width=4)
    for px in (x + 34, x + w - 84):  # survivors in the water
        d.ellipse([px, y + h - 20, px + 11, y + h - 9], fill=(40, 34, 30))
        d.arc([px - 5, y + h - 12, px + 16, y + h - 2], 180, 360,
              fill=(255, 255, 255), width=2)
    rx, ry = x + 6, y + h - 30  # rescue boat
    d.polygon([(rx, ry), (rx + 54, ry), (rx + 44, ry + 13), (rx + 10, ry + 13)],
              fill=(224, 224, 230))
    d.rectangle([rx + 18, ry - 11, rx + 36, ry], fill=(200, 60, 50))
    d.ellipse([rx + 4, ry - 9, rx + 15, ry + 2], fill=(240, 140, 40))


def sc_climate(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    d.ellipse([x + 10, y + 8, x + 38, y + 36], fill=(240, 180, 60))
    for dx, dy in ((-7, 0), (7, 0), (0, -7), (0, 7), (-5, -5), (5, 5)):
        d.line([(x + 24 + dx * 2, y + 22 + dy * 2),
                (x + 24 + dx * 3, y + 22 + dy * 3)], fill=(240, 180, 60), width=3)
    cx, cy, r = x + 78, y + h // 2 + 6, 34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 130, 180))
    d.polygon([(cx - 26, cy - 14), (cx - 4, cy - 26), (cx + 4, cy - 6),
               (cx - 16, cy + 4)], fill=(110, 170, 90))
    d.polygon([(cx + 8, cy + 4), (cx + 26, cy - 4), (cx + 22, cy + 18),
               (cx + 6, cy + 20)], fill=(196, 172, 92))
    d.arc([cx - r - 6, cy - r - 4, cx + r + 6, cy + r + 4], 200, 320,
          fill=(240, 180, 60), width=2)
    # rising bars with the 1.5C line dashed through them
    gx, gy = x + 126, y + h - 10
    for i, bh in enumerate((13, 22, 31, 44)):
        d.rectangle([gx + i * 16, gy - bh, gx + i * 16 + 11, gy],
                    fill=RED if i == 3 else (150, 170, 200))
    for sx in range(gx - 4, gx + 66, 8):
        d.line([(sx, gy - 33), (sx + 4, gy - 33)], fill=(255, 255, 255), width=2)
    d.text((gx + 2, gy - 47), "1.5C", font=ft(SANS_B, 9), fill=(200, 210, 225))
    d.text((gx + 40, gy - 60), "2.05C", font=ft(SERIF_B, 15),
           fill=(255, 255, 255))
    tx = x + w - 30
    d.rectangle([tx, y + 12, tx + 13, y + h - 40], fill=(240, 240, 240))
    d.rectangle([tx + 3, y + 20, tx + 10, y + h - 42], fill=RED)
    d.ellipse([tx - 3, y + h - 46, tx + 16, y + h - 27], fill=RED)
    d.text((x + 124, y + 8), "2C", font=ft(SERIF_B, 26), fill=(255, 255, 255))


def sc_train(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.polygon([(x + w - 70, y + h - 18), (x + w - 34, y + 12), (x + w, y + h - 18)],
              fill=(150, 170, 160))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(96, 96, 96))
    d.line([(x, y + h - 18), (x + w, y + h - 18)], fill=(50, 50, 50), width=3)
    for px in (x + 30, x + 96, x + 162):
        d.line([(px, y + 6), (px, y + h - 18)], fill=(80, 80, 80), width=2)
    d.line([(x, y + 10), (x + w, y + 10)], fill=(80, 80, 80), width=1)
    d.rectangle([x + 10, y + h - 50, x + w - 26, y + h - 20], fill=(40, 80, 60))
    d.rectangle([x + 10, y + h - 56, x + w - 26, y + h - 50], fill=(30, 60, 45))
    for i in range(6):
        d.rectangle([x + 20 + i * 25, y + h - 44, x + 36 + i * 25, y + h - 30],
                    fill=(222, 232, 242))
    d.rectangle([x + w - 40, y + h - 44, x + w - 30, y + h - 20],
                fill=(30, 60, 45))
    d.line([(x + w - 58, y + h - 56), (x + w - 58, y + 14)], fill=(60, 56, 50),
           width=2)
    d.polygon([(x + w - 58, y + 14), (x + w - 30, y + 20), (x + w - 58, y + 27)],
              fill=(200, 60, 50))
    d.rectangle([x + 46, y + 14, x + 104, y + 30], fill=(250, 250, 248))
    d.text((x + 51, y + 17), "TIANJIN", font=ft(SANS_B, 10), fill=NAVY)


def sc_tanker(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.polygon([(x, y), (x + 44, y), (x + 20, y + 26), (x, y + 26)], fill=(170, 150, 110))
    d.polygon([(x + w, y), (x + w - 40, y), (x + w - 18, y + 24), (x + w, y + 24)],
              fill=(170, 150, 110))
    d.rectangle([x, y + h - 20, x + w, y + h], fill=SEA)
    d.rectangle([x + 22, y + h - 42, x + w - 22, y + h - 22], fill=(60, 60, 66))
    d.rectangle([x + 28, y + h - 56, x + 56, y + h - 42], fill=(204, 204, 210))
    for i in range(3):
        d.rectangle([x + 68 + i * 26, y + h - 50, x + 86 + i * 26, y + h - 42],
                    fill=(150, 60, 50))
    d.polygon([(x + 104, y + h - 42), (x + 118, y + h - 64), (x + 130, y + h - 42)],
              fill=FLAME)
    d.ellipse([x + 108, y + 6, x + 140, y + 24], fill=SMOKE)
    for mx in (x + 30, x + 88, x + 144):  # naval mines bobbing in the strait
        my = y + h - 15
        d.ellipse([mx, my, mx + 16, my + 13], fill=(36, 36, 44))
        for dx, dy in ((-5, 2), (16, 2), (5, -5), (5, 14)):
            d.line([(mx + 8, my + 6), (mx + 8 + dx, my + 6 + dy)],
                   fill=(36, 36, 44), width=2)
        d.ellipse([mx + 6, my + 4, mx + 10, my + 8], fill=(200, 60, 50))
    d.rectangle([x + w - 66, y + 8, x + w - 8, y + 28], fill=(250, 250, 248))
    d.text((x + w - 60, y + 11), "$95.53", font=ft(SANS_B, 12), fill=RED)


def sc_court(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 220, 200))
    d.polygon([(x + 18, y + 24), (x + w // 2, y + 6), (x + w - 18, y + 24)],
              fill=(190, 172, 140))
    for i in range(5):
        d.rectangle([x + 28 + i * 30, y + 26, x + 38 + i * 30, y + h - 26],
                    fill=(202, 188, 154))
    d.rectangle([x + 12, y + h - 24, x + w - 12, y + h - 16], fill=(170, 152, 120))
    cx = x + w // 2  # scales of justice in front of the columns
    d.line([(cx, y + 30), (cx, y + h - 30)], fill=(120, 80, 40), width=3)
    d.line([(cx - 26, y + 34), (cx + 26, y + 34)], fill=(120, 80, 40), width=3)
    for px in (cx - 26, cx + 26):
        d.line([(px, y + 34), (px - 8, y + 48)], fill=(120, 80, 40), width=2)
        d.line([(px, y + 34), (px + 8, y + 48)], fill=(120, 80, 40), width=2)
        d.pieslice([px - 11, y + 42, px + 11, y + 56], 0, 180, fill=(150, 108, 16))
    d.line([(x + 34, y + h - 12), (x + 74, y + h - 32)], fill=(120, 80, 40), width=6)
    d.rectangle([x + 66, y + h - 44, x + 86, y + h - 28], fill=(120, 80, 40))
    d.rectangle([x + w - 58, y + 30, x + w - 10, y + 48], fill=NAVY)
    d.text((x + w - 52, y + 33), "9 YEARS", font=ft(SANS_B, 10),
           fill=(255, 255, 255))


def sc_tower(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    d.rectangle([x + 62, y + 12, x + 122, y + h - 6], fill=(70, 84, 108))
    for r in range(5):
        for c in range(3):
            d.rectangle([x + 70 + c * 16, y + 20 + r * 15, x + 80 + c * 16,
                         y + 30 + r * 15], fill=(232, 202, 112))
    d.rectangle([x + 70, y + 20, x + 96, y + 35], fill=(28, 28, 32))
    d.rectangle([x + 128, y + 32, x + 156, y + h - 6], fill=(52, 64, 84))
    d.rectangle([x + 18, y + 36, x + 46, y + h - 6], fill=(58, 70, 92))
    d.line([(x + 14, y + 6), (x + 68, y + 24)], fill=(240, 200, 90), width=3)
    d.line([(x + 30, y + 18), (x + 70, y + 27)], fill=(240, 200, 90), width=2)
    d.ellipse([x + 62, y + 18, x + 84, y + 34], fill=FLAME)
    for dx, dy in ((88, 40), (96, 48), (80, 46)):
        d.ellipse([x + dx, y + dy, x + dx + 4, y + dy + 4], fill=(200, 200, 205))
    d.rectangle([x + 8, y + h - 24, x + 58, y + h - 6], fill=(250, 250, 248))
    d.text((x + 13, y + h - 21), "01:59", font=ft(SANS_B, 11), fill=NAVY)


def sc_tents(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 170, 190))
    d.rectangle([x + w - 46, y + 8, x + w - 12, y + 46], fill=(128, 128, 134))
    d.rectangle([x + w - 33, y + 14, x + w - 25, y + 30], fill=(240, 240, 245))
    d.rectangle([x + w - 37, y + 18, x + w - 21, y + 26], fill=(240, 240, 245))
    for i in range(9):
        d.line([(x + 12 + i * 20, y + 6), (x + 5 + i * 20, y + 26)],
               fill=(224, 238, 252), width=2)
    d.rectangle([x, y + h - 24, x + w, y + h], fill=(70, 110, 150))
    for i in range(4):
        d.arc([x + 8 + i * 48, y + h - 18, x + 40 + i * 48, y + h - 6],
              180, 360, fill=(220, 235, 250), width=2)
    for tx in (x + 8, x + 50, x + 92, x + 128):
        d.polygon([(tx, y + h - 20), (tx + 19, y + h - 46), (tx + 38, y + h - 20)],
                  fill=(238, 232, 218))
        d.polygon([(tx + 14, y + h - 20), (tx + 19, y + h - 34), (tx + 24, y + h - 20)],
                  fill=(150, 140, 120))


def sc_quake(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 44, 40))
    for gy in range(y + 12, y + h - 8, 12):
        d.line([(x + 6, gy), (x + 118, gy)], fill=(46, 64, 58), width=1)
    pts = [(x + 6, y + h // 2), (x + 34, y + h // 2), (x + 44, y + 12),
           (x + 56, y + h - 10), (x + 66, y + 20), (x + 76, y + h // 2),
           (x + 118, y + h // 2)]
    d.line(pts, fill=(120, 230, 140), width=3)
    d.text((x + 8, y + 6), "M5.3", font=ft(SERIF_B, 16), fill=(255, 255, 255))
    hx = x + w - 56
    d.rectangle([hx, y + h - 40, hx + 40, y + h - 8], fill=(204, 184, 154))
    d.polygon([(hx - 4, y + h - 40), (hx + 20, y + h - 54), (hx + 44, y + h - 40)],
              fill=(150, 90, 50))
    d.line([(hx + 12, y + h - 40), (hx + 22, y + h - 24), (hx + 14, y + h - 8)],
           fill=(60, 50, 40), width=2)
    d.line([(x + 4, y + h - 6), (x + 60, y + h - 10), (x + 110, y + h - 5),
            (hx + 20, y + h - 9)], fill=(120, 230, 140), width=2)


def sc_clipper(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 16, 34))
    for i in range(16):
        sx = x + 8 + (i * 37) % (w - 16)
        sy = y + 6 + (i * 23) % (h - 44)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    d.ellipse([x + w - 74, y + h - 54, x + w - 12, y + h + 8], fill=(70, 130, 180))
    d.polygon([(x + w - 60, y + h - 40), (x + w - 42, y + h - 48),
               (x + w - 36, y + h - 32), (x + w - 54, y + h - 26)],
              fill=(110, 170, 90))
    for i in range(7):  # dotted flyby trajectory
        t = i / 6
        px = x + 26 + int(t * (w - 90))
        py = y + 14 + int(t * t * (h - 44))
        d.ellipse([px, py, px + 4, py + 4], fill=(240, 200, 90))
    d.rectangle([x + 52, y + 24, x + 86, y + 40], fill=(214, 214, 220))
    d.rectangle([x + 6, y + 27, x + 50, y + 38], fill=(60, 90, 170))
    d.rectangle([x + 88, y + 27, x + 132, y + 38], fill=(60, 90, 170))
    for px in (x + 16, x + 30, x + 98, x + 112):
        d.line([(px, y + 27), (px, y + 38)], fill=(40, 64, 128), width=1)
    d.ellipse([x + 61, y + 16, x + 77, y + 28], fill=(240, 240, 245))
    d.text((x + 8, y + h - 20), "20:14 UTC", font=ft(SANS_B, 11),
           fill=(240, 200, 90))


def sc_parliament(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 220, 200))
    d.pieslice([x + 26, y + 4, x + 110, y + 46], 180, 360, fill=(190, 172, 140))
    d.rectangle([x + 16, y + 30, x + 120, y + h - 14], fill=(216, 202, 170))
    for i in range(6):
        d.rectangle([x + 24 + i * 16, y + 38, x + 31 + i * 16, y + h - 20],
                    fill=(162, 146, 114))
    d.rectangle([x + 10, y + h - 14, x + 126, y + h - 8], fill=(170, 152, 120))
    d.rectangle([x + 128, y + 12, x + w - 8, y + 46], fill=NAVY)
    d.text((x + 134, y + 15), "363–166", font=ft(SERIF_B, 15),
           fill=(255, 255, 255))
    d.text((x + 134, y + 33), "lower house", font=ft(SANS, 9),
           fill=(200, 210, 225))
    d.text((x + 134, y + 50), "850 SEATS", font=ft(SANS_B, 10), fill=RED)


def sc_armored(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(100, 100, 100))
    d.rectangle([x + w - 42, y + 14, x + w - 18, y + h - 14], fill=(182, 172, 152))
    d.rectangle([x + w - 38, y + 20, x + w - 22, y + 32], fill=(120, 114, 100))
    d.rectangle([x + 20, y + h - 46, x + 116, y + h - 16], fill=(70, 90, 70))
    d.polygon([(x + 116, y + h - 40), (x + 140, y + h - 28), (x + 116, y + h - 16)],
              fill=(70, 90, 70))
    d.rectangle([x + 42, y + h - 58, x + 76, y + h - 46], fill=(60, 78, 60))
    d.rectangle([x + 28, y + h - 40, x + 48, y + h - 30], fill=(200, 216, 228))
    d.ellipse([x + 34, y + h - 24, x + 56, y + h - 2], fill=(30, 30, 30))
    d.ellipse([x + 94, y + h - 24, x + 116, y + h - 2], fill=(30, 30, 30))
    d.line([(x + 60, y + h - 58), (x + 60, y + h - 76)], fill=(60, 56, 50), width=2)
    d.rectangle([x + 60, y + h - 76, x + 84, y + h - 72], fill=(60, 110, 190))
    d.rectangle([x + 60, y + h - 72, x + 84, y + h - 68], fill=(250, 250, 248))
    d.rectangle([x + 60, y + h - 68, x + 84, y + h - 64], fill=(60, 110, 190))
    d.rectangle([x + 8, y + 8, x + 96, y + 24], fill=(250, 250, 248))
    d.text((x + 13, y + 10), "CARREFOUR", font=ft(SANS_B, 11), fill=NAVY)


def sc_village(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 220, 180))
    d.ellipse([x + w - 40, y + 6, x + w - 14, y + 32], fill=(235, 180, 80))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(150, 120, 80))
    for i, tx in enumerate((x + 10, x + 56, x + 102, x + 142)):
        d.polygon([(tx, y + h - 32), (tx + 17, y + h - 52), (tx + 34, y + h - 32)],
                  fill=(140, 90, 50))
        d.rectangle([tx + 4, y + h - 32, tx + 30, y + h - 16],
                    fill=(110, 96, 80) if i == 2 else (192, 162, 122))
    d.polygon([(x + 112, y + h - 52), (x + 122, y + h - 74), (x + 132, y + h - 52)],
              fill=FLAME)
    d.ellipse([x + 110, y + 4, x + 142, y + 24], fill=SMOKE)
    d.line([(x + 30, y + h - 16), (x + 34, y + h - 40)], fill=(110, 80, 50), width=3)
    d.line([(x + 34, y + h - 36), (x + 22, y + h - 48)], fill=(110, 80, 50), width=2)
    d.line([(x + 34, y + h - 38), (x + 46, y + h - 50)], fill=(110, 80, 50), width=2)
    for fx in range(x + 8, x + w - 8, 14):
        d.line([(fx, y + h - 18), (fx, y + h - 10)], fill=(120, 96, 64), width=2)


def sc_famine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 226, 196))
    d.ellipse([x + w - 52, y + 6, x + w - 20, y + 38], fill=(235, 180, 80))
    for dx, dy in ((-8, 0), (8, 0), (0, -8), (0, 8)):
        d.line([(x + w - 36 + dx * 2, y + 22 + dy * 2),
                (x + w - 36 + dx * 3, y + 22 + dy * 3)], fill=(235, 180, 80),
               width=2)
    d.polygon([(x + 14, y + h - 28), (x + 84, y + h - 28), (x + 74, y + h - 8),
               (x + 24, y + h - 8)], fill=(250, 250, 248))
    d.line([(x + 14, y + h - 28), (x + 84, y + h - 28)], fill=(120, 110, 90), width=3)
    d.line([(x + 38, y + h - 58), (x + 50, y + h - 30)], fill=(90, 80, 60), width=3)
    d.polygon([(x + 100, y + h - 24), (x + 144, y + h - 24), (x + 137, y + h - 8),
               (x + 107, y + h - 8)], fill=(250, 250, 248))
    d.line([(x + 100, y + h - 24), (x + 144, y + h - 24)], fill=(120, 110, 90),
           width=3)
    d.rectangle([x + 156, y + h - 42, x + 176, y + h - 8], fill=(176, 128, 84))
    d.line([(x + 158, y + h - 40), (x + 174, y + h - 12)], fill=RED, width=3)
    d.line([(x + 174, y + h - 40), (x + 158, y + h - 12)], fill=RED, width=3)
    for sx in (x + 24, x + 52, x + 118):  # cracked dry earth
        d.line([(sx, y + h - 6), (sx + 8, y + h - 12), (sx + 16, y + h - 5)],
               fill=(170, 140, 96), width=2)
    for sx in (x + 104, x + 116, x + 128):  # dry stalks
        d.line([(sx, y + h - 26), (sx - 4, y + h - 44)], fill=(190, 160, 90),
               width=2)


def sc_yen(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for gy in (y + 22, y + 40, y + 58):
        d.line([(x + 8, gy), (x + w - 8, gy)], fill=(44, 58, 84), width=1)
    pts = [(x + 10, y + h - 16), (x + 44, y + h - 28), (x + 74, y + h - 24),
           (x + 104, y + 26), (x + w - 14, y + 14)]
    d.line(pts, fill=(240, 200, 90), width=3)
    d.polygon([(x + w - 22, y + 9), (x + w - 7, y + 11), (x + w - 15, y + 24)],
              fill=(240, 200, 90))
    d.text((x + 10, y + 7), "161.47", font=ft(SERIF_B, 20), fill=(255, 255, 255))
    d.text((x + 10, y + 31), "yen per dollar", font=ft(SANS, 10),
           fill=(200, 210, 225))
    d.text((x + w - 44, y + h - 34), "¥", font=ft(SERIF_B, 26),
           fill=(240, 200, 90))


# ============================ heroes ============================
HERO_Y = 178
KYIV = ("1 · EUROPE — WAR", "Kyiv counts 25 dead as strikes scar German embassy",
        "90+ injured; 10 dead in Kyiv, 6 at a Kharkiv bus station. "
        "The National Opera was hit; an 80-year-old musician was killed.",
        "BBC · REUTERS", "CONFIRMED")
BOAT = ("2 · WEST AFRICA — MIGRATION",
        "Boat from Senegal capsizes off Mauritania: 224 dead",
        "395 people were aboard; only 171 survived the Atlantic crossing "
        "toward the Canaries.",
        "BBC · SENEGALESE OFFICIALS", "OFFICIAL")
CLIM = ("3 · WORLD — CLIMATE", "November is first month above 2C",
        "Copernicus puts November 2.05C above pre-industrial levels, "
        "0.27C past the old record; 15 days at or above 2C.",
        "AP · COPERNICUS", "OFFICIAL")

if MODE == "A":
    hero_specs = [
        (16, 396, 112, sc_kyiv, "25 DEAD", KYIV, 23, 12),
        (426, 300, 98, sc_boat, "224 DEAD", BOAT, 19, 11),
        (740, 272, 98, sc_climate, "+2.05C", CLIM, 19, 11),
    ]
    dividers = (419, 733)
else:
    hero_specs = [
        (16, 320, 104, sc_kyiv, "25 DEAD", KYIV, 20, 12),
        (352, 320, 104, sc_boat, "224 DEAD", BOAT, 20, 12),
        (688, 320, 104, sc_climate, "+2.05C", CLIM, 20, 12),
    ]
    dividers = (344, 680)

for rank, (x, w, sh, fn, badge_txt, story, hs, bs) in enumerate(hero_specs, 1):
    fn(x, HERO_Y, w, sh)
    rank_badge(d, x + 6, HERO_Y + 6, rank)
    death_badge(d, x + w - 6, HERO_Y + sh - 26, badge_txt)
    story_block(d, x, HERO_Y + sh + 8, w, *story, hs, bs)
for dx in dividers:
    d.line([(dx, HERO_Y), (dx, HERO_Y + 224)], fill=RULE, width=1)

# ============================ card rows ============================
def card_row(y, items):
    for i, (fn, story, hs) in enumerate(items):
        x = 16 + i * 200
        fn(x, y, 190, 72)
        story_block(d, x, y + 78, 190, *story, hs, 10)


ROW_A = [
    (sc_train, ("4 · EAST ASIA — DIPLOMACY", "Kim Jong Un heads home by train",
                "First China state visit ends: tea with Xi at Zhongnanhai, "
                "then a Tianjin stop.", "YONHAP · AP", "CONFIRMED"), 16),
    (sc_tanker, ("5 · MIDDLE EAST — ENERGY", "Iran claims mines hit Hormuz tankers",
                 "Brent $95.53, up a third day; Tehran says 5 tankers were "
                 "hit by mines.", "REUTERS", "CLAIM"), 16),
    (sc_court, ("6 · EAST ASIA — JUSTICE", "Court upholds 5-year term for Kim Keon Hee",
                "Gifts-for-favours ruling takes her total sentence to "
                "9 years.", "REUTERS", "OFFICIAL"), 15),
    (sc_tower, ("7 · MIDDLE EAST — SECURITY", "Missile debris hits Riyadh tower, 4 hurt",
                "Houthi missile intercepted over Olaya at 01:59 local time.",
                "SAUDI CIVIL DEFENCE", "OFFICIAL"), 15),
    (sc_tents, ("8 · MIDDLE EAST — HUMANITARIAN", "Storm floods 20,000+ Gaza tents",
                "1.5m displaced; hospitals swamped by muddy floodwater.",
                "GAZA MEDIA OFFICE", "REPORTED"), 15),
]
card_row(414, ROW_A)
rank_badge(d, 22, 420, 4)
rank_badge(d, 222, 420, 5)

ROW_B = [
    (sc_quake, ("9 · OCEANIA — DISASTER", "Magnitude 5.3 quake shakes Mackay",
                "Queensland, 12:21 AEST, 5km deep; no tsunami threat.",
                "GEOSCIENCE AUSTRALIA", "CONFIRMED"), 15),
    (sc_clipper, ("10 · SPACE — SCIENCE", "Europa Clipper due to skim Earth 20:14 UTC",
                  "About 3,200km west of Africa, bound for Jupiter orbit "
                  "in April 2030.", "NASA JPL", "DUE"), 15),
    (sc_parliament, ("11 · SOUTH ASIA — POLITICS", "India votes today on 850-seat plan",
                     "Upper house decides; lower house passed it 363–166 "
                     "on 1 Dec.", "INDIAN EXPRESS", "DUE"), 15),
    (sc_armored, ("12 · LATIN AMERICA — SECURITY", "Haiti sends troops to retake Carrefour",
                  "Salvadoran troops deploy; the district has been "
                  "gang-held for 3 years.", "FRANCE 24", "REPORTED"), 15),
    (sc_village, ("13 · WEST AFRICA — WAR", "Bandits raid Niger villages: 50+ killed",
                  "Borgu raids burn ~200 homes; hundreds are missing.",
                  "AFP", "REPORTED"), 15),
]
card_row(606, ROW_B)

# ============================ wide row ============================
sc_famine(16, 798, 208, 74)
story_block(d, 232, 798, 424, "14 · HORN OF AFRICA — HUNGER",
            "UN: famine warnings are 'flashing red'",
            "Sudan: 19m people in acute hunger. Somalia: 1.5m at emergency "
            "level. Funding gap $2.8bn.",
            "UN NEWS", "OFFICIAL", 15, 10)
d.line([(664, 798), (664, 876)], fill=RULE, width=1)
sc_yen(672, 798, 150, 74)
story_block(d, 830, 798, 178, "15 · WORLD — MARKETS",
            "Yen past 161; Tokyo calls US",
            "161.47, a 4-month high. Katayama–Bessent call at 14:00 UTC.",
            "REUTERS", "CONFIRMED", 15, 10)

# ============================ bottom: map + also-list ============================
BOT = 884
d.line([(16, BOT - 4), (W - 16, BOT - 4)], fill=RULE, width=1)

MX, MY, MW, MH = 16, BOT + 16, 300, 80
d.text((MX, BOT + 1), "WHERE IT HAPPENED — PINS 1–15", font=ft(SANS_B, 10),
       fill=NAVY)
d.rectangle([MX, MY, MX + MW, MY + MH], fill=(214, 226, 232),
            outline=(150, 160, 170), width=1)
LAND = (170, 186, 160)


def land(pts):
    d.polygon([(MX + px, MY + py * MH // 150) for px, py in pts], fill=LAND)


land([(18, 30), (70, 18), (95, 34), (80, 62), (52, 74), (26, 58)])
land([(62, 80), (88, 84), (92, 116), (74, 138), (60, 104)])
land([(128, 22), (168, 16), (182, 34), (160, 48), (132, 42)])
land([(132, 52), (176, 50), (190, 84), (168, 118), (140, 96), (130, 70)])
land([(184, 20), (262, 14), (284, 40), (252, 66), (196, 52), (182, 36)])
land([(238, 104), (272, 100), (282, 122), (250, 132), (238, 120)])
PINS = {1: (170, 34), 2: (128, 66), 3: (150, 130), 4: (252, 28), 5: (202, 44),
        6: (268, 48), 7: (196, 66), 8: (180, 48), 9: (268, 112), 10: (104, 130),
        11: (222, 58), 12: (66, 72), 13: (142, 78), 14: (176, 86), 15: (282, 22)}
for n, (px, py) in PINS.items():
    py = py * MH // 150
    d.ellipse([MX + px - 8, MY + py - 8, MX + px + 8, MY + py + 8], fill=RED)
    lbl = str(n)
    d.text((MX + px - d.textlength(lbl, font=ft(SANS_B, 9)) / 2, MY + py - 6),
           lbl, font=ft(SANS_B, 9), fill=(255, 255, 255))
d.text((MX, MY + MH + 3), "Pin 3 is global (climate); pin 10 flies tonight.",
       font=ft(SANS, 9), fill=MUTED)
d.text((MX, MY + MH + 14),
       "OFFICIAL authority · CONFIRMED 2+ outlets · REPORTED one ·",
       font=ft(SANS, 8), fill=MUTED)
d.text((MX, MY + MH + 23), "CLAIM one side's word · DUE scheduled today.",
       font=ft(SANS, 8), fill=MUTED)

ALSO = [
    "16 Hasina postpones Bangladesh return (Reuters)",
    "17 Papua: 17 dead; Prabowo orders protection (CNA)",
    "18 Congo: FRN nears Uvira; 6,000 fled (Reuters)",
    "19 Lebanon: Turk presses states on war crimes (Reuters)",
    "20 Washington: Huang faces Senate 15:00 UTC (WSJ) DUE",
    "21 London: UK sanctions 5 Rassvet firms (FCDO)",
    "22 Zaporizhzhia: Moscow proposes 5 Dec truce (IAEA)",
    "23 Washington: Trump clears Syria aid (Reuters)",
    "24 Brussels: Rubio: war could 'metastasize' (Reuters)",
    "25 Oslo: Nobel chief Frydnes denied term (Reuters)",
    "26 Kyiv: Ukraine awaits 60 Patriot sign-off (Reuters)",
    "27 Markets: dollar 21-month high, 104.9 (Reuters)",
    "28 Tech: Salesforce outlook sinks shares 11% (Reuters)",
    "29 Geneva: chess Sindarov leads Gukesh 4.5–2.5 (FIDE)",
    "30 Port Moresby: Bougainville bid rejected (AP)",
    "31 Cape Town: 122 bodies in funeral-fraud probe (SAPS)",
    "32 Guatemala City: nightclub shooting kills 7 (AFP)",
    "33 Australia: 40C-plus heatwave (Insurance Business)",
]
AX = 332
d.text((AX, BOT + 1), "AND ALSO — STORIES 16–33", font=ft(SANS_B, 11), fill=NAVY)
d.text((AX + 212, BOT + 2), "every item names its source", font=ft(SANS, 9),
       fill=MUTED)
for i, item in enumerate(ALSO):
    col = 0 if i < 9 else 1
    row = i if i < 9 else i - 9
    x = AX + col * 344
    y = BOT + 16 + row * 11.5
    num, rest = item.split(" ", 1)
    d.text((x, y), num, font=ft(SANS_B, 10), fill=RED)
    size = 10
    while d.textlength(rest, font=ft(SANS, size)) > 316 and size > 8:
        size -= 1
    d.text((x + 24, y), rest, font=ft(SANS, size), fill=(50, 46, 42))

DY = BOT + 122
d.line([(AX, DY - 4), (W - 16, DY - 4)], fill=RULE, width=1)
d.text((AX, DY),
       "Every story above happened, was confirmed or first reported Thu 3 Dec 2026; scenes are drawn, not photographs.",
       font=ft(SANS, 8), fill=MUTED)
d.text((AX, DY + 10),
       "Not 3 Dec: Buffett died 1 Dec · Lebanon report 1 Dec · Huang closed-door 1 Dec (Senate today) · Ukraine strikes fell 2 Dec, count of 25 confirmed 3 Dec.",
       font=ft(SANS, 8), fill=MUTED)

img = img.quantize(colors=160, dither=Image.Dither.NONE)
img.save("entry.png", optimize=True)
print("saved entry.png", img.size, "MODE", MODE)

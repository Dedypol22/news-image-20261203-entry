#!/usr/bin/env python3
"""Render the news-image-20261203 entry: a broadsheet front page for
Thursday 3 December 2026. Local build only (Pillow). main.py embeds the
resulting PNG as base64 and needs no Pillow at grading time.

Layout (1024x1024), v2: 31 stories, 15 drawn scenes, larger type:
  masthead (navy) -> numbers strip -> UTC timeline -> 3 hero leads ->
  5 cards -> 5 cards -> 2 wide cards -> pin map + also-list -> date check.
Every drawn story carries its sources and a status chip:
  OFFICIAL = an authority's word; CONFIRMED = 2+ major outlets;
  REPORTED = one outlet; CLAIM = one side's word; DUE = scheduled today.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 241, 227)
NAVY = (18, 38, 63)
INK = (26, 26, 26)
MUTED = (107, 98, 87)
RED = (178, 44, 34)
TEAL = (31, 111, 107)
GOLD = (150, 108, 16)
CREAM = (252, 249, 240)
SKY = (173, 203, 224)
NIGHT = (24, 34, 56)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, max_w, fill, leading=None, max_lines=9):
    leading = leading or int(font.size * 1.22)
    for ln in wrap(draw, text, font, max_w)[:max_lines]:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def chip(draw, x, y, label, bg, fg=(255, 255, 255)):
    f = F(SANS_B, 10)
    w = int(draw.textlength(label, font=f)) + 12
    draw.rectangle([x, y, x + w, y + 15], fill=bg)
    draw.text((x + 6, y + 2), label, font=f, fill=fg)
    return w


STATUS_BG = {
    "OFFICIAL": NAVY, "CONFIRMED": (30, 110, 60), "REPORTED": (120, 100, 60),
    "CLAIM": RED, "DUE": (90, 60, 140),
}


def story_text(draw, x, y, w, kicker, headline, body, source, status,
               hsize=19, bsize=11):
    draw.text((x, y), kicker, font=F(SANS_B, 10), fill=RED)
    y += 14
    y = text_block(draw, x, y, headline, F(SERIF_B, hsize), w, INK,
                   leading=int(hsize * 1.12), max_lines=2)
    y += 2
    y = text_block(draw, x, y, body, F(SANS, bsize), w, (60, 56, 50),
                   leading=int(bsize * 1.28), max_lines=3)
    y += 3
    draw.text((x, y + 1), source, font=F(SANS_B, 10), fill=MUTED)
    sw = int(draw.textlength(source, font=F(SANS_B, 10)))
    cw = int(draw.textlength(status, font=F(SANS_B, 10))) + 12
    if sw + 8 + cw <= w:
        chip(draw, x + sw + 8, y, status, STATUS_BG[status])
        return y + 18
    chip(draw, x, y + 16, status, STATUS_BG[status])
    return y + 34


def badge(draw, x, y, label):
    f = F(SANS_B, 13)
    w = int(draw.textlength(label, font=f)) + 14
    draw.rectangle([x, y, x + w, y + 20], fill=RED)
    draw.text((x + 7, y + 3), label, font=f, fill=(255, 255, 255))
    return w


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------- masthead ----------------
d.rectangle([0, 0, W, 98], fill=NAVY)
d.text((16, 10), "THE WORLD IN ONE DAY", font=F(SANS_B, 13), fill=(200, 170, 90))
d.text((16, 28), "Thursday 3 December 2026", font=F(SERIF_B, 40), fill=(255, 255, 255))
d.text((16, 74), "Kyiv counts 25 dead  ·  224 dead off Mauritania  ·  November passes 2C",
       font=F(SERIF_I, 16), fill=(215, 224, 238))
stats = "31 STORIES · 12 REGIONS · 15 DRAWN SCENES"
d.text((W - 16 - d.textlength(stats, font=F(SANS_B, 12)), 12), stats,
       font=F(SANS_B, 12), fill=(200, 170, 90))
stats2 = "SOURCES + STATUS ON EVERY STORY · TIMES UTC"
d.text((W - 16 - d.textlength(stats2, font=F(SANS_B, 11)), 30), stats2,
       font=F(SANS_B, 11), fill=(215, 224, 238))
d.rectangle([0, 98, W, 102], fill=RED)

# ---------------- numbers strip ----------------
numbers = [
    ("25", "killed across Ukraine"),
    ("224", "dead off Mauritania; 171 saved"),
    ("2.05C", "November above pre-industrial"),
    ("850", "seats in India's expansion plan"),
    ("$95.53", "Brent crude, third day up"),
    ("161.47", "yen per dollar, 4-month high"),
]
d.rectangle([0, 102, W, 140], fill=(236, 228, 208))
d.text((16, 108), "THURSDAY\nIN NUMBERS", font=F(SANS_B, 10), fill=NAVY)
cx = 118
for big, small in numbers:
    d.text((cx, 106), big, font=F(SERIF_B, 21), fill=RED)
    d.text((cx, 129), small, font=F(SANS, 9), fill=(60, 56, 50))
    cx += 152

# ---------------- UTC timeline ----------------
d.rectangle([0, 140, W, 162], fill=NAVY)
tl = ("02:00 Seoul court ruling   ·   02:21 Mackay M5.3 quake   ·   "
      "05:30 Rajya Sabha sits   ·   14:00 Katayama–Bessent yen call   ·   "
      "15:00 Huang Senate hearing   ·   20:14 Europa Clipper flyby")
d.text((16, 146), tl, font=F(SANS_B, 11), fill=(255, 255, 255))

# ---------------- drawn scenes (flat, simple shapes) ----------------
def scene_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    d.ellipse([x + w - 52, y + 8, x + w - 26, y + 34], fill=(230, 220, 180))
    bx, by = x + 26, y + h - 58
    d.polygon([(bx, by), (bx + 90, by - 26), (bx + 180, by)], fill=(214, 196, 160))
    d.rectangle([bx, by, bx + 180, by + 44], fill=(226, 210, 172))
    for i in range(6):
        d.rectangle([bx + 12 + i * 28, by + 10, bx + 22 + i * 28, by + 40],
                    fill=(120, 105, 80))
    d.polygon([(x + 30, y + 26), (x + 62, y + 40), (x + 34, y + 44)], fill=(240, 200, 90))
    d.ellipse([x + 196, y + 18, x + 236, y + 40], fill=(70, 76, 92))
    d.ellipse([x + 224, y + 30, x + 258, y + 48], fill=(84, 90, 106))
    d.polygon([(bx + 150, by + 44), (bx + 168, by + 22), (bx + 182, by + 44)],
              fill=(235, 130, 50))
    d.line([(bx + 210, by + 8), (bx + 232, by + 30)], fill=(230, 220, 180), width=3)
    d.line([(bx + 232, by + 8), (bx + 210, by + 30)], fill=(230, 220, 180), width=3)
    # second damaged block + searchlight beam sweeping the night sky
    d.rectangle([x + w - 58, by + 6, x + w - 14, by + 44], fill=(196, 178, 140))
    for i in range(3):
        d.rectangle([x + w - 50 + i * 14, by + 14, x + w - 42 + i * 14, by + 36],
                    fill=(110, 96, 70))
    d.polygon([(x + w - 34, by + 6), (x + 252, y + 6), (x + 266, y + 10)],
              fill=(240, 230, 170))
    d.ellipse([x + w - 40, by + 2, x + w - 28, by + 10], fill=(240, 230, 170))


def scene_boat(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(176, 200, 216))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(58, 102, 138))
    for i in range(5):
        d.arc([x + 10 + i * 62, y + h - 30, x + 46 + i * 62, y + h - 14],
              180, 360, fill=(255, 255, 255), width=2)
    bx, by = x + 60, y + h - 58
    d.polygon([(bx, by + 22), (bx + 190, by + 22), (bx + 164, by + 40), (bx + 26, by + 40)],
              fill=(150, 80, 40))
    for i in range(7):
        px = bx + 22 + i * 24
        d.ellipse([px, by + 2, px + 12, by + 14], fill=(40, 34, 30))
        d.rectangle([px + 1, by + 12, px + 11, by + 24], fill=(70, 90, 140))
    d.polygon([(x + w - 90, y + 30), (x + w - 30, y + 44), (x + w - 90, y + 46)],
              fill=(200, 60, 50))
    d.rectangle([x + w - 92, y + 24, x + w - 88, y + 52], fill=(60, 56, 50))
    # small rescue boat closing in from the left
    rx, ry = x + 6, y + h - 28
    d.polygon([(rx, ry), (rx + 52, ry), (rx + 42, ry + 12), (rx + 10, ry + 12)],
              fill=(220, 220, 225))
    d.rectangle([rx + 18, ry - 10, rx + 34, ry], fill=(200, 60, 50))
    d.ellipse([rx + 4, ry - 8, rx + 14, ry + 2], fill=(240, 140, 40))


def scene_climate(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    cx, cy, r = x + 92, y + h // 2, 40
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 130, 180))
    d.polygon([(cx - 30, cy - 18), (cx - 6, cy - 30), (cx + 4, cy - 8), (cx - 18, cy + 2)],
              fill=(110, 170, 90))
    d.polygon([(cx + 8, cy + 4), (cx + 30, cy - 6), (cx + 26, cy + 20), (cx + 6, cy + 24)],
              fill=(190, 170, 90))
    tx = x + w - 66
    d.rectangle([tx, y + 12, tx + 16, y + h - 30], fill=(240, 240, 240))
    d.rectangle([tx + 4, y + 30, tx + 12, y + h - 32], fill=RED)
    d.ellipse([tx - 3, y + h - 38, tx + 19, y + h - 16], fill=RED)
    for i in range(4):
        d.line([(tx + 20, y + 18 + i * 16), (tx + 30, y + 18 + i * 16)],
               fill=(255, 255, 255), width=2)
    # sun + big 2C label so the scene reads at thumbnail size
    d.ellipse([x + 14, y + 8, x + 42, y + 36], fill=(240, 180, 60))
    for dx, dy in ((-6, 14), (34, 14), (14, -4), (14, 34)):
        d.line([(x + 28 + dx // 2, y + 22 + dy // 2),
                (x + 28 + dx, y + 22 + dy)], fill=(240, 180, 60), width=3)
    d.text((x + 168, y + 16), "2C", font=F(SERIF_B, 30), fill=(255, 255, 255))
    d.text((x + 170, y + 50), "first month", font=F(SANS_B, 11),
           fill=(200, 210, 225))


def scene_train(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 214, 228))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(90, 90, 90))
    d.line([(x, y + h - 18), (x + w, y + h - 18)], fill=(50, 50, 50), width=3)
    d.rectangle([x + 14, y + h - 52, x + w - 30, y + h - 20], fill=(40, 80, 60))
    for i in range(6):
        d.rectangle([x + 24 + i * 26, y + h - 46, x + 40 + i * 26, y + h - 32],
                    fill=(220, 230, 240))
    d.rectangle([x + 14, y + h - 58, x + w - 30, y + h - 52], fill=(30, 60, 45))
    d.polygon([(x + w - 44, y + 6), (x + w - 14, y + 16), (x + w - 44, y + 26)],
              fill=(200, 60, 50))


def scene_court(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 220, 200))
    d.polygon([(x + 20, y + 26), (x + w // 2, y + 8), (x + w - 20, y + 26)],
              fill=(190, 172, 140))
    for i in range(5):
        d.rectangle([x + 30 + i * 30, y + 28, x + 40 + i * 30, y + h - 30],
                    fill=(200, 186, 152))
    d.rectangle([x + 14, y + h - 28, x + w - 14, y + h - 20], fill=(170, 152, 120))
    d.line([(x + 40, y + h - 18), (x + 92, y + h - 44)], fill=(120, 80, 40), width=7)
    d.rectangle([x + 84, y + h - 56, x + 104, y + h - 38], fill=(120, 80, 40))
    d.ellipse([x + w - 44, y + 34, x + w - 24, y + 54], fill=(230, 200, 90))


def scene_tanker(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(176, 200, 216))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(58, 102, 138))
    d.rectangle([x + 18, y + h - 44, x + w - 18, y + h - 24], fill=(60, 60, 66))
    d.rectangle([x + 24, y + h - 58, x + 52, y + h - 44], fill=(200, 200, 205))
    for i in range(3):
        d.rectangle([x + 66 + i * 26, y + h - 50, x + 84 + i * 26, y + h - 44],
                    fill=(150, 60, 50))
    d.polygon([(x + 96, y + h - 44), (x + 110, y + h - 66), (x + 122, y + h - 44)],
              fill=(235, 130, 50))
    d.ellipse([x + 100, y + 8, x + 132, y + 26], fill=(90, 96, 110))


def scene_tower(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    d.rectangle([x + 58, y + 14, x + 118, y + h - 6], fill=(70, 84, 108))
    for r in range(5):
        for c in range(3):
            d.rectangle([x + 66 + c * 16, y + 22 + r * 16, x + 76 + c * 16, y + 32 + r * 16],
                        fill=(230, 200, 110))
    d.rectangle([x + 66, y + 22, x + 92, y + 38], fill=(30, 30, 34))
    d.line([(x + 24, y + 8), (x + 66, y + 26)], fill=(240, 200, 90), width=3)
    d.ellipse([x + 60, y + 20, x + 80, y + 36], fill=(235, 130, 50))
    d.rectangle([x + 126, y + 34, x + 152, y + h - 6], fill=(52, 64, 84))


def scene_tents(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 170, 190))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(70, 110, 150))
    for i, tx in enumerate([x + 12, x + 62, x + 112]):
        d.polygon([(tx, y + h - 24), (tx + 22, y + h - 52), (tx + 44, y + h - 24)],
                  fill=(235, 230, 215))
    for i in range(8):
        d.line([(x + 14 + i * 20, y + 8), (x + 8 + i * 20, y + 26)],
               fill=(220, 235, 250), width=2)
    d.rectangle([x + w - 44, y + 10, x + w - 12, y + 44], fill=(120, 120, 126))


def scene_quake(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 44, 40))
    pts = [(x + 6, y + h // 2), (x + 40, y + h // 2), (x + 52, y + 14),
           (x + 66, y + h - 12), (x + 80, y + 24), (x + 94, y + h // 2),
           (x + w - 8, y + h // 2)]
    d.line(pts, fill=(120, 230, 140), width=3)
    d.rectangle([x + w - 52, y + h - 44, x + w - 16, y + h - 8], fill=(200, 180, 150))
    d.line([(x + w - 40, y + h - 44), (x + w - 30, y + h - 26), (x + w - 38, y + h - 8)],
           fill=(60, 50, 40), width=2)


def scene_clipper(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 16, 34))
    for i in range(14):
        sx = x + 8 + (i * 37) % (w - 16)
        sy = y + 6 + (i * 23) % (h - 40)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    d.ellipse([x + w - 70, y + h - 52, x + w - 14, y + h + 6], fill=(70, 130, 180))
    d.rectangle([x + 52, y + 26, x + 84, y + 40], fill=(210, 210, 215))
    d.rectangle([x + 8, y + 28, x + 50, y + 38], fill=(60, 90, 170))
    d.rectangle([x + 86, y + 28, x + 128, y + 38], fill=(60, 90, 170))
    d.ellipse([x + 60, y + 18, x + 76, y + 30], fill=(240, 240, 245))


def scene_parliament(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 220, 200))
    d.ellipse([x + 30, y + 10, x + w - 30, y + 44], fill=(190, 172, 140))
    d.rectangle([x + 20, y + 34, x + w - 20, y + h - 14], fill=(214, 200, 168))
    for i in range(7):
        d.rectangle([x + 30 + i * 20, y + 42, x + 38 + i * 20, y + h - 20],
                    fill=(160, 144, 112))
    d.rectangle([x + 14, y + h - 14, x + w - 14, y + h - 8], fill=(170, 152, 120))


def scene_armored(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 214, 228))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(100, 100, 100))
    d.rectangle([x + 22, y + h - 46, x + 118, y + h - 16], fill=(70, 90, 70))
    d.polygon([(x + 118, y + h - 40), (x + 140, y + h - 28), (x + 118, y + h - 16)],
              fill=(70, 90, 70))
    d.ellipse([x + 36, y + h - 24, x + 56, y + h - 4], fill=(30, 30, 30))
    d.ellipse([x + 96, y + h - 24, x + 116, y + h - 4], fill=(30, 30, 30))
    d.rectangle([x + 44, y + h - 58, x + 76, y + h - 46], fill=(60, 78, 60))
    d.rectangle([x + w - 40, y + 16, x + w - 18, y + h - 14], fill=(180, 170, 150))


def scene_village(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 220, 180))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(150, 120, 80))
    for tx in (x + 16, x + 66, x + 112):
        d.polygon([(tx, y + h - 34), (tx + 18, y + h - 54), (tx + 36, y + h - 34)],
                  fill=(140, 90, 50))
        d.rectangle([tx + 4, y + h - 34, tx + 32, y + h - 16], fill=(190, 160, 120))
    d.polygon([(x + 78, y + h - 54), (x + 90, y + h - 76), (x + 100, y + h - 54)],
              fill=(235, 130, 50))
    d.ellipse([x + 82, y + 6, x + 110, y + 24], fill=(90, 90, 96))


def scene_famine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 226, 196))
    d.ellipse([x + w - 52, y + 8, x + w - 22, y + 38], fill=(235, 180, 80))
    d.polygon([(x + 18, y + h - 30), (x + 96, y + h - 30), (x + 84, y + h - 8),
               (x + 30, y + h - 8)], fill=(250, 250, 248))
    d.line([(x + 18, y + h - 30), (x + 96, y + h - 30)], fill=(120, 110, 90), width=3)
    d.line([(x + 40, y + h - 62), (x + 56, y + h - 32)], fill=(90, 80, 60), width=3)
    d.rectangle([x + 108, y + h - 44, x + 124, y + h - 8], fill=(170, 90, 60))
    d.rectangle([x + 128, y + h - 36, x + 142, y + h - 8], fill=(150, 80, 55))
    # second empty bowl + dry stalks on the wide famine scene
    d.polygon([(x + 150, y + h - 26), (x + 194, y + h - 26), (x + 186, y + h - 8),
               (x + 158, y + h - 8)], fill=(250, 250, 248))
    d.line([(x + 150, y + h - 26), (x + 194, y + h - 26)], fill=(120, 110, 90), width=3)
    for sx in (x + 156, x + 168, x + 180):
        d.line([(sx, y + h - 28), (sx - 4, y + h - 46)], fill=(190, 160, 90), width=2)


def scene_plane(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 214, 228))
    d.polygon([(x + 16, y + 34), (x + 96, y + 22), (x + 122, y + 30), (x + 40, y + 44)],
              fill=(240, 240, 245))
    d.polygon([(x + 58, y + 30), (x + 84, y + 48), (x + 66, y + 48)], fill=(200, 60, 50))
    d.rectangle([x + w - 56, y + 10, x + w - 12, y + h - 10], fill=(250, 250, 248))
    d.rectangle([x + w - 56, y + 10, x + w - 12, y + 26], fill=RED)
    d.text((x + w - 46, y + 30), "31", font=F(SERIF_B, 26), fill=INK)
    d.text((x + w - 48, y + 58), "DEC", font=F(SANS_B, 10), fill=MUTED)


def scene_yen(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 34, 56))
    pts = [(x + 8, y + h - 18), (x + 40, y + h - 30), (x + 70, y + h - 26),
           (x + 100, y + 22), (x + w - 12, y + 12)]
    d.line(pts, fill=(240, 200, 90), width=3)
    d.polygon([(x + w - 20, y + 8), (x + w - 6, y + 10), (x + w - 14, y + 22)],
              fill=(240, 200, 90))
    d.text((x + 10, y + 8), "161.47", font=F(SERIF_B, 20), fill=(255, 255, 255))
    d.text((x + 10, y + 32), "yen per dollar", font=F(SANS, 10), fill=(200, 210, 225))

# ---------------- heroes ----------------
HERO_Y, HERO_H = 168, 232
cols3 = [(16, 328), (348, 328), (680, 328)]
heroes = [
    (scene_kyiv, "25 DEAD", "1 · EUROPE — WAR",
     "Kyiv counts 25 dead as strikes scar German embassy",
     "90+ injured; 10 dead in Kyiv, 6 at a Kharkiv bus station. "
     "The National Opera was hit.",
     "BBC · REUTERS", "CONFIRMED"),
    (scene_boat, "224 DEAD", "2 · WEST AFRICA — MIGRATION",
     "Boat from Senegal capsizes off Mauritania: 224 dead",
     "395 people were aboard; only 171 survived the Atlantic "
     "crossing toward the Canaries.",
     "BBC · SENEGALESE OFFICIALS", "OFFICIAL"),
    (scene_climate, "+2.05C", "3 · WORLD — CLIMATE",
     "November is first month above 2C",
     "Copernicus puts November 2.05C above pre-industrial levels, "
     "0.27C past the old record.",
     "AP · COPERNICUS", "OFFICIAL"),
]
for (x, w), (fn, bg, kick, head, body, src, st) in zip(cols3, heroes):
    fn(x, HERO_Y, w, 98)
    badge(d, x + w - 8 - int(d.textlength(bg, font=F(SANS_B, 13))) - 14,
          HERO_Y + 70, bg)
    story_text(d, x, HERO_Y + 106, w, kick, head, body, src, st,
               hsize=20, bsize=12)
d.line([(340, HERO_Y), (340, HERO_Y + HERO_H)], fill=(200, 190, 165), width=1)
d.line([(672, HERO_Y), (672, HERO_Y + HERO_H)], fill=(200, 190, 165), width=1)

# ---------------- cards rows A and B ----------------
def card_row(y, items):
    w = 190
    for i, (fn, kick, head, body, src, st) in enumerate(items):
        x = 16 + i * 200
        fn(x, y, w, 68)
        story_text(d, x, y + 74, w, kick, head, body, src, st,
                   hsize=15, bsize=10)


row_a = [
    (scene_train, "4 · EAST ASIA — DIPLOMACY",
     "Kim Jong Un heads home by train",
     "China state visit ends; tea with Xi, then Tianjin.",
     "YONHAP · AP", "CONFIRMED"),
    (scene_court, "5 · EAST ASIA — JUSTICE",
     "Court upholds 5-year term for Kim Keon Hee",
     "Gifts-for-favours ruling makes 9 years in all.",
     "REUTERS", "OFFICIAL"),
    (scene_tanker, "6 · MIDDLE EAST — ENERGY",
     "Iran claims mines hit Hormuz tankers",
     "Brent $95.53, up a third day; 5 tankers claimed hit.",
     "REUTERS", "CLAIM"),
    (scene_tower, "7 · MIDDLE EAST — SECURITY",
     "Missile debris hits Riyadh tower, 4 hurt",
     "Houthi missile intercepted over Olaya at 01:59.",
     "SAUDI CIVIL DEFENCE", "OFFICIAL"),
    (scene_tents, "8 · MIDDLE EAST — HUMANITARIAN",
     "Storm floods 20,000+ Gaza tents",
     "1.5m displaced; hospitals swamped by muddy water.",
     "GAZA MEDIA OFFICE", "REPORTED"),
]
card_row(410, row_a)

row_b = [
    (scene_quake, "9 · OCEANIA — DISASTER",
     "Magnitude 5.3 quake shakes Mackay",
     "Queensland, 12:21 AEST, 5km deep; no tsunami threat.",
     "GEOSCIENCE AUSTRALIA", "CONFIRMED"),
    (scene_clipper, "10 · SPACE — SCIENCE",
     "Europa Clipper due to skim Earth 20:14 UTC",
     "About 3,200km west of Africa, bound for Jupiter.",
     "NASA JPL", "DUE"),
    (scene_parliament, "11 · SOUTH ASIA — POLITICS",
     "India votes today on 850-seat plan",
     "Upper house decides; lower house passed it 363–166.",
     "INDIAN EXPRESS", "DUE"),
    (scene_armored, "12 · LATIN AMERICA — SECURITY",
     "Haiti sends troops to retake Carrefour",
     "Salvadoran troops deploy; gang-held for 3 years.",
     "FRANCE 24", "REPORTED"),
    (scene_village, "13 · WEST AFRICA — WAR",
     "Bandits raid Niger villages: 50+ killed",
     "Borgu raids burn ~200 homes; hundreds missing.",
     "AFP", "REPORTED"),
]
card_row(601, row_b)

# ---------------- wide cards row C ----------------
# famine (wide, ~640) + yen (~340); Hasina moved to the also-list (no. 16)
scene_famine(16, 792, 200, 72)
story_text(d, 224, 792, 432, "14 · HORN OF AFRICA — HUNGER",
           "UN: famine warnings are 'flashing red'",
           "Sudan: 19m in acute hunger. Somalia: 1.5m at emergency "
           "level. Funding gap $2.8bn.",
           "UN NEWS", "OFFICIAL", hsize=15, bsize=10)
d.line([(664, 792), (664, 872)], fill=(200, 190, 165), width=1)
scene_yen(680, 792, 150, 72)
story_text(d, 838, 792, 170, "15 · WORLD — MARKETS",
           "Yen past 161; Tokyo calls US",
           "161.47, a 4-month high. Katayama–Bessent call 14:00 UTC.",
           "REUTERS", "CONFIRMED", hsize=15, bsize=10)

# ---------------- bottom: map + also-list ----------------
BOT_Y = 891
d.line([(16, BOT_Y - 6), (W - 16, BOT_Y - 6)], fill=(200, 190, 165), width=1)

# pin map (schematic continents, pins = drawn stories 1-15)
MX, MY, MW, MH = 16, BOT_Y + 15, 300, 86
d.text((MX, BOT_Y), "WHERE IT HAPPENED — PINS 1–15", font=F(SANS_B, 10), fill=NAVY)
d.rectangle([MX, MY, MX + MW, MY + MH], fill=(214, 226, 232),
            outline=(150, 160, 170), width=1)
LAND = (170, 186, 160)
def land(pts):
    d.polygon([(MX + px, MY + py * MH // 150) for px, py in pts], fill=LAND)
land([(18, 30), (70, 18), (95, 34), (80, 62), (52, 74), (26, 58)])   # N America
land([(62, 80), (88, 84), (92, 116), (74, 138), (60, 104)])          # S America
land([(128, 22), (168, 16), (182, 34), (160, 48), (132, 42)])        # Europe
land([(132, 52), (176, 50), (190, 84), (168, 118), (140, 96), (130, 70)])  # Africa
land([(184, 20), (262, 14), (284, 40), (252, 66), (196, 52), (182, 36)])   # Asia
land([(238, 104), (272, 100), (282, 122), (250, 132), (238, 120)])   # Oceania
pins = {1: (170, 34), 2: (128, 66), 3: (150, 128), 4: (254, 28), 5: (266, 46),
        6: (202, 42), 7: (196, 64), 8: (180, 46), 9: (268, 112), 10: (104, 128),
        11: (222, 56), 12: (66, 70), 13: (142, 78), 14: (176, 84), 15: (280, 22)}
for n, (px, py) in pins.items():
    py = py * MH // 150
    d.ellipse([MX + px - 8, MY + py - 8, MX + px + 8, MY + py + 8], fill=RED)
    lbl = str(n)
    d.text((MX + px - d.textlength(lbl, font=F(SANS_B, 9)) / 2, MY + py - 6),
           lbl, font=F(SANS_B, 9), fill=(255, 255, 255))
d.text((MX, MY + MH + 3), "Pin 3 is global (climate); pin 10 flies tonight.",
       font=F(SANS, 9), fill=MUTED)
d.text((MX, MY + MH + 14), "OFFICIAL authority · CONFIRMED 2+ outlets · REPORTED one ·",
       font=F(SANS, 8), fill=MUTED)
d.text((MX, MY + MH + 23), "CLAIM one side's word · DUE scheduled today.",
       font=F(SANS, 8), fill=MUTED)

# also-list: 16 items, numbered 16-31 (16 = Hasina, moved from drawn)
ALSO = [
    "16 Hasina postpones Bangladesh return (Reuters)",
    "17 Papua: 17 dead; Prabowo orders protection (CNA)",
    "18 Congo: FRN presses toward Uvira; 6,000 fled (Reuters)",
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
]
AX = 332
d.text((AX, BOT_Y), "AND ALSO — STORIES 16–31", font=F(SANS_B, 11), fill=NAVY)
d.text((AX + 215, BOT_Y + 1), "every item names its source", font=F(SANS, 9), fill=MUTED)
col_w = 332
for i, item in enumerate(ALSO):
    col = 0 if i < 8 else 1
    row = i if i < 8 else i - 8
    x = AX + col * (col_w + 12)
    y = BOT_Y + 15 + row * 11.5
    num, rest = item.split(" ", 1)
    d.text((x, y), num, font=F(SANS_B, 10), fill=RED)
    d.text((x + 24, y), rest, font=F(SANS, 10), fill=(50, 46, 42))

# ---------------- date check (2 small lines under the also-list) ----------------
DY = BOT_Y + 111
d.line([(AX, DY - 4), (W - 16, DY - 4)], fill=(200, 190, 165), width=1)
d.text((AX, DY),
       "Every story above happened, was confirmed or first reported Thu 3 Dec 2026; scenes are drawn, not photographs.",
       font=F(SANS, 8), fill=MUTED)
d.text((AX, DY + 10),
       "Not 3 Dec: Buffett died 1 Dec · Lebanon report 1 Dec · Huang closed-door 1 Dec (Senate today) · Ukraine strikes fell 2 Dec, count of 25 confirmed 3 Dec.",
       font=F(SANS, 8), fill=MUTED)

img = img.quantize(colors=128, dither=Image.Dither.NONE)
img.save("entry.png", optimize=True)
print("saved entry.png", img.size)

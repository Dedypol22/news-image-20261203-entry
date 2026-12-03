#!/usr/bin/env python3
"""Render the news-image-20261203 entry: a broadsheet front page for
Thursday 3 December 2026. Local build only (Pillow). main.py copies the
resulting PNG byte for byte and needs no Pillow at grading time.

Version 3 builds two candidates from the same verified spec and keeps
the stronger one as entry.png:

  Candidate A (lavenderhawk style): 31 stories, 10 regions, hero trio
    Kyiv / Kim wraps up Beijing visit / Mauritania boat, compact
    timeline strip, rich readable scenes.
  Candidate B (ikancesi/rubyowl style): 35 dated stories, 12 regions,
    hero trio Kyiv / Mauritania boat / November passes 2C, a prominent
    proportional UTC day timeline, 15 drawn scenes, denser detail.

Both keep the v2 foundation: navy masthead, large type, also-list at
10px, bright daylight heroes, every scene in frame, 1024x1024. Every
drawn story carries its sources and a status chip:
  OFFICIAL = an authority's word; CONFIRMED = 2+ major outlets;
  REPORTED = one outlet; CLAIM = one side's word; DUE = scheduled today.

Usage:  python3 render.py              -> entry.png (chosen candidate)
        python3 render.py candidates   -> /tmp/candA.png, /tmp/candB.png
                                          plus 300px thumbnails
"""
import random
import sys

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
RULE = (200, 190, 165)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

CHOSEN = "B"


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
               hsize=19, bsize=11, body_lines=3):
    """Kicker, headline, body, then a fixed footer row: source left,
    status chip right-aligned, so every card footer lines up."""
    draw.text((x, y), kicker, font=F(SANS_B, 10), fill=RED)
    y += 14
    y = text_block(draw, x, y, headline, F(SERIF_B, hsize), w, INK,
                   leading=int(hsize * 1.12), max_lines=2)
    y += 2
    y = text_block(draw, x, y, body, F(SANS, bsize), w, (60, 56, 50),
                   leading=int(bsize * 1.28), max_lines=body_lines)
    y += 4
    cw = int(draw.textlength(status, font=F(SANS_B, 10))) + 12
    sfont = F(SANS_B, 10)
    if draw.textlength(source, font=sfont) + cw + 6 > w:
        sfont = F(SANS_B, 9)
    draw.text((x, y + 1), source, font=sfont, fill=MUTED)
    chip(draw, x + w - cw, y, status, STATUS_BG[status])
    return y + 18


def badge(draw, x, y, label):
    f = F(SANS_B, 14)
    w = int(draw.textlength(label, font=f)) + 16
    draw.rectangle([x, y, x + w, y + 22], fill=RED)
    draw.text((x + 8, y + 4), label, font=f, fill=(255, 255, 255))
    return w


# ---------------- scene helpers ----------------

def vgrad(draw, x, y, w, h, top, bottom):
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)


def sun(draw, cx, cy, r, color=(245, 190, 70)):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    for dx, dy in ((-r - 7, 0), (r + 7, 0), (0, -r - 7), (0, r + 7),
                   (-r - 5, -r - 5), (r + 5, -r - 5), (-r - 5, r + 5),
                   (r + 5, r + 5)):
        draw.line([(cx + dx * 0.72, cy + dy * 0.72), (cx + dx, cy + dy)],
                  fill=color, width=3)


def cloud(draw, cx, cy, s, color=(250, 250, 248)):
    draw.ellipse([cx - s, cy - s // 2, cx + s, cy + s // 2], fill=color)
    draw.ellipse([cx - s // 2, cy - s, cx + s // 2, cy + s // 3], fill=color)


def smoke(draw, cx, cy, s, color=(96, 98, 108)):
    draw.ellipse([cx - s, cy - s // 2, cx + s, cy + s // 2], fill=color)
    draw.ellipse([cx - s // 2, cy - s, cx + s // 2, cy + s // 3],
                 fill=tuple(min(v + 22, 255) for v in color))


def person(draw, px, py, s=1.0, body=(52, 64, 96), skin=(46, 38, 32)):
    r = max(int(5 * s), 3)
    draw.ellipse([px - r, py - 2 * r, px + r, py], fill=skin)
    draw.rectangle([px - r, py, px + r, py + int(11 * s)], fill=body)


def waves(draw, x, y, w, color=(255, 255, 255), n=6, step=54):
    for i in range(n):
        wx = x + 6 + i * step
        draw.arc([wx, y, wx + 34, y + 14], 180, 360, fill=color, width=2)


def windows(draw, x, y, cols, rows, dx=16, dy=16, lit=(240, 205, 110),
            dark=(90, 96, 110), seed=7):
    rng = random.Random(seed)
    for r in range(rows):
        for c in range(cols):
            col = lit if rng.random() < 0.55 else dark
            draw.rectangle([x + c * dx, y + r * dy,
                            x + c * dx + 9, y + r * dy + 11], fill=col)


def frame(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], outline=(150, 140, 118), width=1)


# ---------------- drawn scenes (flat, layered, daylight where apt) ----------------

def scene_kyiv(d, x, y, w, h):
    vgrad(d, x, y, w, h, (120, 160, 200), (240, 205, 150))
    sun(d, x + 36, y + 20, 11)
    cloud(d, x + 110, y + 16, 16)
    # missile trail arcing in from the left, under the sun
    d.line([(x + 8, y + 38), (x + 80, y + 30), (x + 140, y + 36)],
           fill=(235, 220, 180), width=3)
    d.polygon([(x + 136, y + 32), (x + 152, y + 40), (x + 136, y + 44)],
              fill=(240, 200, 90))
    # embassy: pediment, columns, German flag, one shattered wing
    bx, by = x + 60, y + h - 52
    d.polygon([(bx, by), (bx + 100, by - 20), (bx + 200, by)], fill=(214, 196, 160))
    d.rectangle([bx + 98, by - 34, bx + 101, by - 18], fill=(60, 56, 50))
    d.rectangle([bx + 101, by - 34, bx + 127, by - 29], fill=(30, 30, 30))
    d.rectangle([bx + 101, by - 29, bx + 127, by - 24], fill=(200, 60, 50))
    d.rectangle([bx + 101, by - 24, bx + 127, by - 19], fill=(240, 200, 90))
    d.rectangle([bx, by, bx + 200, by + 46], fill=(232, 216, 178))
    for i in range(7):
        d.rectangle([bx + 12 + i * 27, by + 10, bx + 22 + i * 27, by + 42],
                    fill=(130, 112, 82))
    d.rectangle([bx + 158, by + 8, bx + 196, by + 42], fill=(70, 62, 54))
    d.polygon([(bx + 164, by + 42), (bx + 178, by + 16), (bx + 192, by + 42)],
              fill=(235, 130, 50))
    smoke(d, bx + 190, by - 2, 20)
    smoke(d, bx + 214, by - 16, 14)
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(110, 100, 80))
    person(d, bx + 30, y + h - 22, 1.0, body=(40, 48, 70))
    person(d, bx + 48, y + h - 22, 1.0, body=(90, 60, 50))
    frame(d, x, y, w, h)


def scene_boat(d, x, y, w, h):
    vgrad(d, x, y, w, h, (150, 190, 220), (215, 232, 240))
    sun(d, x + w - 42, y + 24, 12)
    cloud(d, x + 60, y + 18, 18)
    d.rectangle([x, y + h - 36, x + w, y + h], fill=(52, 100, 140))
    waves(d, x, y + h - 34, w, n=6, step=54)
    waves(d, x + 20, y + h - 18, w, n=5, step=60)
    # capsizing hull, tilted, stern flag still flying
    bx, by = x + 92, y + h - 60
    d.polygon([(bx, by + 26), (bx + 196, by + 6), (bx + 176, by + 34),
               (bx + 24, by + 44)], fill=(150, 80, 40))
    d.polygon([(bx + 8, by + 26), (bx + 196, by + 6), (bx + 190, by + 16),
               (bx + 20, by + 34)], fill=(110, 58, 30))
    d.rectangle([bx + 178, by - 22, bx + 182, by + 8], fill=(60, 56, 50))
    d.polygon([(bx + 182, by - 22), (bx + 214, by - 15), (bx + 182, by - 8)],
              fill=(30, 140, 80))
    for i in range(6):
        px = bx + 26 + i * 28
        py = by + 16 - i * 2
        person(d, px, py, 0.9, body=(70, 90, 140))
    # survivors in the water with orange life rings
    for px, py in ((x + 40, y + h - 30), (x + 70, y + h - 22),
                   (bx + 120, y + h - 26), (bx + 210, y + h - 30)):
        d.ellipse([px - 8, py - 4, px + 8, py + 8], fill=(240, 140, 40))
        d.ellipse([px - 4, py - 10, px + 4, py - 2], fill=(46, 38, 32))
    # rescue boat closing in from the left
    rx, ry = x + 10, y + h - 30
    d.polygon([(rx, ry), (rx + 58, ry), (rx + 46, ry + 13), (rx + 10, ry + 13)],
              fill=(228, 228, 232))
    d.rectangle([rx + 20, ry - 11, rx + 38, ry], fill=(200, 60, 50))
    frame(d, x, y, w, h)


def scene_climate(d, x, y, w, h):
    vgrad(d, x, y, w, h, (16, 28, 56), (40, 70, 110))
    rng = random.Random(11)
    for _ in range(16):
        sx, sy = x + rng.randrange(6, w - 6), y + rng.randrange(4, h - 30)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    sun(d, x + 30, y + 24, 11)
    hero = w >= 250
    cx = x + int(w * 0.30)
    cy, r = y + h // 2 + 4, min(42, h // 2 - 6)
    s = r / 42.0
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 130, 180))
    d.polygon([(cx + int(-32 * s), cy + int(-18 * s)),
               (cx + int(-6 * s), cy + int(-32 * s)),
               (cx + int(6 * s), cy + int(-8 * s)),
               (cx + int(-18 * s), cy + int(4 * s))], fill=(110, 170, 90))
    d.polygon([(cx + int(8 * s), cy + int(6 * s)),
               (cx + int(32 * s), cy + int(-6 * s)),
               (cx + int(28 * s), cy + int(22 * s)),
               (cx + int(6 * s), cy + int(26 * s))], fill=(190, 170, 90))
    d.arc([cx - r, cy - 12, cx + r, cy + 12], 0, 180, fill=(180, 210, 230), width=2)
    d.arc([cx - 14, cy - r, cx + 14, cy + r], 270, 90, fill=(180, 210, 230), width=2)
    tx2 = x + int(w * 0.52)
    d.text((tx2, y + 10), "2C", font=F(SERIF_B, 32 if hero else 26),
           fill=(255, 255, 255))
    if hero:
        d.text((tx2 + 2, y + 42), "first month", font=F(SANS_B, 10),
               fill=(200, 210, 225))
    tx = x + w - (58 if hero else 34)
    # rising temperature arrow under the label, ending before the thermometer
    ax0 = cx + r + 10
    tipx = tx - 14
    d.line([(ax0, y + h - 10), (ax0 + 24, y + h - 20), (tipx, y + 40)],
           fill=(240, 140, 60), width=4)
    d.polygon([(tipx - 8, y + 34), (tipx + 8, y + 38), (tipx - 2, y + 48)],
              fill=(240, 140, 60))
    tw = 16 if hero else 12
    d.rectangle([tx, y + 12, tx + tw, y + h - 28], fill=(240, 240, 240))
    d.rectangle([tx + 3, y + 24, tx + tw - 3, y + h - 30], fill=RED)
    d.ellipse([tx - 3, y + h - 36, tx + tw + 3, y + h - 14], fill=RED)
    for i in range(4):
        d.line([(tx + tw + 3, y + 18 + i * 14), (tx + tw + 12, y + 18 + i * 14)],
               fill=(255, 255, 255), width=2)
    frame(d, x, y, w, h)


def scene_train(d, x, y, w, h):
    vgrad(d, x, y, w, h, (150, 190, 220), (225, 236, 242))
    sun(d, x + 36, y + 22, 11)
    d.polygon([(x + 120, y + h - 30), (x + 190, y + 22), (x + 262, y + h - 30)],
              fill=(140, 160, 150))
    d.polygon([(x + w - 90, y + h - 30), (x + w - 40, y + 30), (x + w, y + h - 30)],
              fill=(120, 145, 135))
    d.line([(x, y + 26), (x + w, y + 26)], fill=(90, 90, 90), width=2)
    for px in (x + 30, x + 150, x + w - 40):
        d.line([(px, y + 26), (px, y + h - 16)], fill=(90, 90, 90), width=2)
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(95, 95, 95))
    d.line([(x, y + h - 18), (x + w, y + h - 18)], fill=(50, 50, 50), width=3)
    # carriages with lit windows, flag on the rear carriage; card-width
    # scenes get one full-width carriage so nothing is clipped
    if w >= 250:
        carriages = [(x + 16, 126), (x + 150, 126)]
    else:
        carriages = [(x + 10, w - 52)]
    for cx0, cw2 in carriages:
        d.rectangle([cx0, y + h - 54, cx0 + cw2, y + h - 20], fill=(40, 80, 60))
        d.rectangle([cx0, y + h - 60, cx0 + cw2, y + h - 54], fill=(28, 58, 44))
        windows(d, cx0 + 10, y + h - 46, max(cw2 // 24, 3), 1, dx=23, dy=14,
                lit=(225, 235, 245), dark=(160, 185, 200), seed=cx0)
    if h >= 80:
        d.rectangle([x + 22, y + h - 84, x + 26, y + h - 58], fill=(60, 56, 50))
        d.polygon([(x + 26, y + h - 84), (x + 58, y + h - 76),
                   (x + 26, y + h - 68)], fill=(200, 60, 50))
    else:
        d.rectangle([x + 16, y + 2, x + 19, y + 10], fill=(60, 56, 50))
        d.polygon([(x + 19, y + 2), (x + 38, y + 6), (x + 19, y + 10)],
                  fill=(200, 60, 50))
    person(d, x + w - 30, y + h - 28, 1.0, body=(30, 30, 34))
    frame(d, x, y, w, h)


def scene_court(d, x, y, w, h):
    vgrad(d, x, y, w, h, (200, 215, 230), (238, 230, 205))
    sun(d, x + w - 26, y + 14, 9)
    d.polygon([(x + 18, y + 24), (x + w // 2, y + 6), (x + w - 18, y + 24)],
              fill=(190, 172, 140))
    d.ellipse([x + w // 2 - 8, y + 15, x + w // 2 + 8, y + 27], fill=(150, 130, 96))
    for i in range(5):
        d.rectangle([x + 30 + i * 30, y + 26, x + 41 + i * 30, y + h - 24],
                    fill=(206, 192, 158))
    d.rectangle([x + 14, y + h - 22, x + w - 14, y + h - 16], fill=(170, 152, 120))
    d.rectangle([x + 8, y + h - 16, x + w - 8, y + h - 9], fill=(150, 134, 104))
    # gavel resting on the steps
    d.line([(x + 36, y + h - 12), (x + 84, y + h - 34)], fill=(120, 80, 40), width=7)
    d.rectangle([x + 76, y + h - 46, x + 98, y + h - 28], fill=(120, 80, 40))
    # scales of justice, right side
    sx = x + w - 42
    d.line([(sx, y + 26), (sx, y + h - 20)], fill=(120, 100, 60), width=3)
    d.line([(sx - 18, y + 32), (sx + 18, y + 32)], fill=(120, 100, 60), width=3)
    for px in (sx - 18, sx + 18):
        d.line([(px - 8, y + 44), (px, y + 32), (px + 8, y + 44)],
               fill=(120, 100, 60), width=2)
        d.arc([px - 9, y + 38, px + 9, y + 52], 0, 180, fill=(190, 150, 60), width=3)
    frame(d, x, y, w, h)


def scene_tanker(d, x, y, w, h):
    vgrad(d, x, y, w, h, (150, 190, 220), (215, 232, 240))
    sun(d, x + w - 30, y + 16, 9)
    cloud(d, x + 44, y + 14, 12)
    d.rectangle([x, y + h - 24, x + w, y + h], fill=(52, 100, 140))
    waves(d, x, y + h - 22, w, n=4, step=46)
    d.rectangle([x + 16, y + h - 46, x + w - 16, y + h - 26], fill=(60, 60, 66))
    d.rectangle([x + 22, y + h - 56, x + 52, y + h - 46], fill=(205, 205, 210))
    windows(d, x + 26, y + h - 52, 2, 1, dx=12, dy=10, seed=3)
    for i in range(3):
        d.rectangle([x + 64 + i * 27, y + h - 52, x + 84 + i * 27, y + h - 46],
                    fill=(150, 60, 50))
    d.polygon([(x + 98, y + h - 46), (x + 112, y + 6), (x + 124, y + h - 46)],
              fill=(235, 130, 50))
    smoke(d, x + 116, y + 10, 10)
    # spiked mines bobbing in the strait
    for mx in (x + 40, x + 150):
        my = y + h - 14
        d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(40, 40, 46))
        for dx, dy in ((-9, 0), (9, 0), (0, -9), (-6, -6), (6, -6)):
            d.line([(mx, my), (mx + dx, my + dy)], fill=(40, 40, 46), width=2)
    frame(d, x, y, w, h)


def scene_tower(d, x, y, w, h):
    vgrad(d, x, y, w, h, (90, 110, 150), (240, 200, 150))
    d.rectangle([x + 54, y + 12, x + 118, y + h - 6], fill=(74, 88, 112))
    windows(d, x + 62, y + 20, 3, 3, dx=17, dy=12, seed=5)
    d.rectangle([x + 62, y + 20, x + 92, y + 34], fill=(30, 30, 34))
    d.rectangle([x + 126, y + 30, x + 154, y + h - 6], fill=(58, 70, 92))
    windows(d, x + 131, y + 36, 1, 2, dx=14, dy=12, seed=9)
    d.rectangle([x + 18, y + 44, x + 46, y + h - 6], fill=(64, 78, 100))
    # interceptor streak meeting the incoming missile
    d.line([(x + 14, y + 8), (x + 66, y + 26)], fill=(240, 200, 90), width=3)
    d.line([(x + 150, y + 6), (x + 78, y + 24)], fill=(235, 130, 50), width=3)
    d.ellipse([x + 62, y + 18, x + 84, y + 36], fill=(235, 130, 50))
    d.ellipse([x + 68, y + 22, x + 78, y + 32], fill=(250, 210, 120))
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(80, 74, 66))
    frame(d, x, y, w, h)


def scene_tents(d, x, y, w, h):
    vgrad(d, x, y, w, h, (130, 155, 180), (190, 205, 215))
    for i in range(9):
        d.line([(x + 12 + i * 20, y + 6), (x + 6 + i * 20, y + 26)],
               fill=(225, 238, 250), width=2)
    d.rectangle([x + w - 46, y + 8, x + w - 12, y + 46], fill=(126, 126, 132))
    d.rectangle([x + w - 33, y + 16, x + w - 25, y + 38], fill=(200, 60, 50))
    d.rectangle([x + w - 40, y + 23, x + w - 18, y + 31], fill=(200, 60, 50))
    d.rectangle([x, y + h - 24, x + w, y + h], fill=(70, 110, 150))
    waves(d, x, y + h - 22, w, n=4, step=44)
    for tx in (x + 10, x + 54, x + 98):
        d.polygon([(tx, y + h - 22), (tx + 20, y + h - 50), (tx + 40, y + h - 22)],
                  fill=(238, 232, 218))
        d.polygon([(tx + 14, y + h - 22), (tx + 20, y + h - 36), (tx + 26, y + h - 22)],
                  fill=(120, 110, 90))
    person(d, x + 132, y + h - 34, 0.9, body=(60, 70, 90))
    frame(d, x, y, w, h)


def scene_quake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 42, 38))
    d.rectangle([x + 6, y + 8, x + w - 62, y + h - 26], fill=(20, 32, 28),
                outline=(90, 120, 100), width=1)
    pts = [(x + 10, y + h // 2), (x + 34, y + h // 2), (x + 44, y + 16),
           (x + 56, y + h - 34), (x + 66, y + 24), (x + 78, y + h // 2),
           (x + w - 66, y + h // 2)]
    d.line(pts, fill=(120, 230, 140), width=3)
    d.text((x + 10, y + h - 22), "M5.3", font=F(SANS_B, 13), fill=(160, 240, 175))
    # tilted house on cracked ground
    hx, hy = x + w - 54, y + h - 46
    d.polygon([(hx, hy), (hx + 20, hy - 14), (hx + 40, hy)], fill=(150, 90, 60))
    d.rectangle([hx + 3, hy, hx + 37, hy + 28], fill=(205, 185, 155))
    d.line([(hx + 22, hy), (hx + 16, hy + 14), (hx + 24, hy + 28)],
           fill=(70, 58, 44), width=2)
    d.line([(x + w - 60, y + h - 10), (x + w - 40, y + h - 16),
            (x + w - 22, y + h - 9)], fill=(200, 180, 140), width=2)
    frame(d, x, y, w, h)


def scene_clipper(d, x, y, w, h):
    vgrad(d, x, y, w, h, (8, 14, 32), (18, 32, 64))
    rng = random.Random(23)
    for _ in range(22):
        sx, sy = x + rng.randrange(4, w - 4), y + rng.randrange(3, h - 24)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # Earth limb, bottom right, with cloud swirls
    d.ellipse([x + w - 76, y + h - 54, x + w - 8, y + h + 12], fill=(70, 130, 180))
    d.arc([x + w - 66, y + h - 40, x + w - 20, y + h - 16], 200, 340,
          fill=(200, 225, 240), width=3)
    d.arc([x + w - 58, y + h - 26, x + w - 26, y + h - 8], 200, 330,
          fill=(200, 225, 240), width=2)
    # dashed flyby trajectory
    for i in range(7):
        tx0 = x + 12 + i * 18
        d.line([(tx0, y + h - 20 - i * 2), (tx0 + 9, y + h - 22 - i * 2)],
               fill=(240, 200, 90), width=2)
    # spacecraft: bus, dish, two solar wings
    d.rectangle([x + 56, y + 24, x + 88, y + 40], fill=(212, 212, 218))
    d.rectangle([x + 10, y + 27, x + 54, y + 37], fill=(60, 90, 170))
    d.rectangle([x + 90, y + 27, x + 134, y + 37], fill=(60, 90, 170))
    for gx in (x + 22, x + 34, x + 102, x + 114):
        d.line([(gx, y + 27), (gx, y + 37)], fill=(40, 60, 120), width=1)
    d.ellipse([x + 62, y + 14, x + 82, y + 28], fill=(242, 242, 246))
    d.text((x + 10, y + 6), "20:14 UTC", font=F(SANS_B, 11), fill=(240, 200, 90))
    d.rectangle([x, y + h, x + w, y + h + 16], fill=PAPER)
    frame(d, x, y, w, h)


def scene_parliament(d, x, y, w, h):
    vgrad(d, x, y, w, h, (170, 200, 225), (240, 230, 205))
    sun(d, x + 28, y + 16, 9)
    d.ellipse([x + 34, y + 6, x + w - 34, y + 30], fill=(190, 172, 140))
    d.rectangle([x + w // 2 - 2, y + 2, x + w // 2 + 2, y + 12], fill=(120, 100, 70))
    d.polygon([(x + w // 2 + 2, y + 2), (x + w // 2 + 18, y + 6),
               (x + w // 2 + 2, y + 11)], fill=(230, 130, 50))
    d.rectangle([x + 20, y + 26, x + w - 20, y + h - 16], fill=(218, 204, 172))
    for i in range(7):
        d.rectangle([x + 30 + i * 20, y + 30, x + 39 + i * 20, y + h - 20],
                    fill=(160, 144, 112))
    d.rectangle([x + 14, y + h - 16, x + w - 14, y + h - 10], fill=(170, 152, 120))
    d.rectangle([x + w - 52, y + h - 38, x + w - 14, y + h - 20], fill=NAVY)
    d.text((x + w - 46, y + h - 35), "850", font=F(SANS_B, 13), fill=(255, 255, 255))
    for px in (x + 34, x + 52, x + 70):
        person(d, px, y + h - 22, 0.8, body=(70, 70, 80))
    frame(d, x, y, w, h)


def scene_armored(d, x, y, w, h):
    vgrad(d, x, y, w, h, (160, 195, 225), (230, 238, 242))
    d.rectangle([x + w - 44, y + 14, x + w - 16, y + h - 14], fill=(184, 174, 154))
    windows(d, x + w - 40, y + 20, 1, 2, dx=14, dy=12, seed=4)
    d.rectangle([x + 6, y + 26, x + 30, y + h - 14], fill=(196, 186, 166))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(100, 100, 100))
    d.rectangle([x + 24, y + h - 48, x + 120, y + h - 18], fill=(70, 90, 70))
    d.polygon([(x + 120, y + h - 42), (x + 144, y + h - 29), (x + 120, y + h - 18)],
              fill=(70, 90, 70))
    d.rectangle([x + 46, y + h - 60, x + 80, y + h - 48], fill=(60, 78, 60))
    d.line([(x + 80, y + h - 54), (x + 104, y + h - 58)], fill=(50, 60, 50), width=3)
    d.ellipse([x + 38, y + h - 26, x + 58, y + h - 6], fill=(30, 30, 30))
    d.ellipse([x + 98, y + h - 26, x + 118, y + h - 6], fill=(30, 30, 30))
    person(d, x + 154, y + h - 30, 0.95, body=(60, 78, 60))
    person(d, x + 168, y + h - 30, 0.95, body=(60, 78, 60))
    frame(d, x, y, w, h)


def scene_village(d, x, y, w, h):
    vgrad(d, x, y, w, h, (240, 210, 160), (246, 226, 190))
    sun(d, x + w - 32, y + 18, 10)
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(150, 120, 80))
    for tx in (x + 14, x + 62, x + 110):
        d.polygon([(tx, y + h - 30), (tx + 18, y + h - 46), (tx + 36, y + h - 30)],
                  fill=(140, 90, 50))
        d.rectangle([tx + 4, y + h - 30, tx + 32, y + h - 14], fill=(194, 164, 124))
        d.rectangle([tx + 14, y + h - 24, tx + 22, y + h - 14], fill=(90, 64, 40))
    d.polygon([(x + 74, y + h - 46), (x + 86, y + 4), (x + 98, y + h - 46)],
              fill=(235, 130, 50))
    d.polygon([(x + 80, y + h - 46), (x + 86, y + 14), (x + 92, y + h - 46)],
              fill=(250, 200, 90))
    smoke(d, x + 96, y + 12, 10)
    person(d, x + 156, y + h - 26, 0.9, body=(90, 70, 50))
    frame(d, x, y, w, h)


def scene_famine(d, x, y, w, h):
    vgrad(d, x, y, w, h, (244, 224, 186), (240, 226, 196))
    sun(d, x + w - 36, y + 22, 12)
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(196, 160, 104))
    # cracked dry earth
    for cx0 in (x + 24, x + 70, x + 120, x + 160):
        d.line([(cx0, y + h - 16), (cx0 + 10, y + h - 8), (cx0 + 22, y + h - 14)],
               fill=(140, 108, 64), width=2)
    # two empty bowls, spoon resting in the first
    for bx in (x + 20, x + 118):
        d.pieslice([bx, y + h - 46, bx + 74, y + h - 12], 0, 180,
                   fill=(250, 250, 248), outline=(120, 110, 90), width=2)
        d.line([(bx, y + h - 29), (bx + 74, y + h - 29)], fill=(120, 110, 90), width=3)
    d.line([(x + 44, y + h - 52), (x + 56, y + h - 32)], fill=(90, 80, 60), width=3)
    d.ellipse([x + 38, y + h - 58, x + 50, y + h - 48], fill=(120, 110, 90))
    # dry stalks + aid sacks waiting empty
    for sx in (x + 102, x + 112, x + 196):
        d.line([(sx, y + h - 20), (sx - 4, y + h - 42)], fill=(190, 160, 90), width=2)
    d.rectangle([x + 168, y + h - 44, x + 184, y + h - 18], fill=(170, 90, 60))
    d.rectangle([x + 186, y + h - 36, x + 200, y + h - 18], fill=(150, 80, 55))
    frame(d, x, y, w, h)


def scene_yen(d, x, y, w, h):
    vgrad(d, x, y, w, h, (20, 30, 52), (30, 44, 70))
    for gy in (y + 18, y + 36, y + 54):
        d.line([(x + 8, gy), (x + w - 8, gy)], fill=(52, 68, 96), width=1)
    pts = [(x + 10, y + h - 16), (x + 42, y + h - 28), (x + 72, y + h - 24),
           (x + 102, y + 24), (x + w - 14, y + 14)]
    d.line(pts, fill=(240, 200, 90), width=3)
    d.polygon([(x + w - 22, y + 10), (x + w - 7, y + 12), (x + w - 15, y + 24)],
              fill=(240, 200, 90))
    d.text((x + 10, y + 8), "161.47", font=F(SERIF_B, 21), fill=(255, 255, 255))
    d.text((x + 10, y + 33), "yen per dollar", font=F(SANS, 10), fill=(200, 210, 225))
    d.text((x + w - 34, y + h - 30), "¥", font=F(SERIF_B, 26), fill=(240, 200, 90))
    frame(d, x, y, w, h)


# ---------------- story data (facts only from the verified spec) ----------------

KYIV = ("1 · EUROPE — WAR", "Kyiv counts 25 dead as strikes scar German embassy",
        "90+ injured; 10 dead in Kyiv, 6 at a Kharkiv bus station. "
        "National Opera hit; count confirmed Thu 3 Dec.",
        "BBC · REUTERS", "CONFIRMED")
BOAT = ("2 · WEST AFRICA — MIGRATION", "Boat from Senegal capsizes off Mauritania: 224 dead",
        "395 people aboard; 171 saved. The Atlantic crossing was bound "
        "for Spain, via the Canaries.",
        "BBC · SENEGALESE OFFICIALS", "OFFICIAL")
CLIMATE = ("3 · WORLD — CLIMATE", "November is first month above 2C",
           "Copernicus: +2.05C vs 1850–1900, beating Dec 2023 by 0.27C; "
           "15 days at or above 2C.",
           "AP · COPERNICUS", "OFFICIAL")
TRAIN_B = ("4 · EAST ASIA — DIPLOMACY", "Kim Jong Un heads home by train",
           "First China state visit ends: tea with Xi, Tianjin, home.",
           "YONHAP · AP", "CONFIRMED")
TRAIN_A = ("2 · EAST ASIA — DIPLOMACY", "Kim wraps up Beijing visit, heads home by train",
           "First state visit to China ends: tea with Xi at Zhongnanhai, "
           "a Tianjin stop, then the train home.",
           "YONHAP · AP", "CONFIRMED")
COURT = ("EAST ASIA — JUSTICE", "Court upholds 5-year term for Kim Keon Hee",
         "Ruled Thu 02:00 UTC; total now 9 years in all.",
         "REUTERS", "OFFICIAL")
TANKER = ("MIDDLE EAST — ENERGY", "Iran says mines hit tankers in Hormuz",
          "Guards claim 5 tankers hit Tue; Brent $95.53, up a 3rd day.",
          "REUTERS", "CLAIM")
TOWER = ("MIDDLE EAST — SECURITY", "Missile debris hits Riyadh tower, 4 hurt",
         "Houthi missile intercepted over Olaya at 01:59 local.",
         "SAUDI CIVIL DEFENCE", "OFFICIAL")
TENTS = ("MIDDLE EAST — HUMANITARIAN", "Storm floods 20,000+ Gaza tents",
         "1.5m displaced; hospitals swamped by floodwater.",
         "GAZA MEDIA OFFICE", "REPORTED")
QUAKE = ("OCEANIA — DISASTER", "Magnitude 5.3 quake shakes Mackay",
         "02:21 UTC, 5km deep; no tsunami threat.",
         "GEOSCIENCE AUS · ABC", "CONFIRMED")
CLIPPER = ("SPACE — SCIENCE", "Europa Clipper due to skim Earth 20:14 UTC",
           "About 3,200km west of Africa, bound for Jupiter.",
           "NASA JPL", "DUE")
PARLIAMENT = ("SOUTH ASIA — POLITICS", "India votes today on 850-seat plan",
              "Rajya Sabha sits 05:30 UTC; lower house passed it 363–166.",
              "INDIAN EXPRESS", "DUE")
ARMORED = ("LATIN AMERICA — SECURITY", "Haiti deploys troops to retake Carrefour",
           "Salvadoran troops deploy; gang-held for 3 years.",
           "FRANCE 24", "REPORTED")
VILLAGE = ("WEST AFRICA — WAR", "Bandits raid Niger villages: 50+ killed",
           "Borgu raids burn ~200 homes; hundreds missing.",
           "AFP", "REPORTED")
FAMINE = ("HORN OF AFRICA — HUNGER", "UN: famine warnings are 'flashing red'",
          "Sudan: 19m in acute hunger. Somalia: 1.5m at emergency "
          "level. Funding gap $2.8bn.",
          "UN NEWS", "OFFICIAL")
YEN = ("WORLD — MARKETS", "Yen past 161; Tokyo calls US",
       "161.47, a 4-month high; call at 14:00 UTC.",
       "REUTERS", "CONFIRMED")

ALSO_B = [
    "16 Hasina postpones 16 Dec Bangladesh return (Reuters)",
    "17 Papua: 17 dead; Prabowo orders civilian protection (CNA)",
    "18 Lebanon: UN's Turk presses states on war crimes (Reuters)",
    "19 Washington: Nvidia's Huang faces Senate 15:00 UTC (WSJ) DUE",
    "20 London: UK sanctions 5 Rassvet firms (FCDO)",
    "21 Zaporizhzhia: Moscow proposes 5 Dec truce (IAEA)",
    "22 Washington: Trump clears Syria for US military aid (Reuters)",
    "23 Brussels: Rubio warns war could 'metastasize' (Reuters)",
    "24 Oslo: Nobel chief Frydnes denied new term (Reuters)",
    "25 Kyiv: Ukraine awaits sign-off on 60 Patriots (Reuters)",
    "26 Moscow: Russia protests attack on vessels off Libya (Reuters)",
    "27 Markets: dollar at 21-month high, index 104.9 (Reuters)",
    "28 Tech: Salesforce outlook sinks shares 11% (Reuters)",
    "29 New Delhi: opposition cries 'seat chori' (Indian Express)",
    "30 Geneva chess: Sindarov leads Gukesh 4.5–2.5 (FIDE)",
    "31 Port Moresby: Bougainville independence bid rejected (AP)",
    "32 Guatemala City: nightclub shooting kills 7 (AFP)",
    "33 Tokyo: Nikkei +0.6% as weak yen lifts exporters (Reuters)",
    "34 Sudan: basic diet costs up 130% since February (WFP)",
    "35 World: 2026 on track above 1.5C (Copernicus)",
]

ALSO_A = [
    "16 Hasina postpones 16 Dec Bangladesh return (Reuters)",
    "17 Lebanon: UN's Turk presses states on war crimes (Reuters)",
    "18 London: UK sanctions 5 Rassvet firms (FCDO)",
    "19 Zaporizhzhia: Moscow proposes 5 Dec truce (IAEA)",
    "20 Brussels: Rubio warns war could 'metastasize' (Reuters)",
    "21 Oslo: Nobel chief Frydnes denied new term (Reuters)",
    "22 Kyiv: Ukraine awaits sign-off on 60 Patriots (Reuters)",
    "23 Moscow: Russia protests attack on vessels off Libya (Reuters)",
    "24 Markets: dollar at 21-month high, index 104.9 (Reuters)",
    "25 New Delhi: opposition cries 'seat chori' (Indian Express)",
    "26 Geneva chess: Sindarov leads Gukesh 4.5–2.5 (FIDE)",
    "27 Port Moresby: Bougainville independence bid rejected (AP)",
    "28 Guatemala City: nightclub shooting kills 7 (AFP)",
    "29 Tokyo: Nikkei +0.6% as weak yen lifts exporters (Reuters)",
    "30 Sudan: basic diet costs up 130% since February (WFP)",
    "31 World: 2026 on track above 1.5C (Copernicus)",
]

# pin positions on the 300x100 schematic map, per candidate numbering
PINS_B = {1: (168, 24), 2: (122, 48), 3: (150, 84), 4: (244, 18), 5: (258, 36),
          6: (202, 36), 7: (192, 50), 8: (180, 34), 9: (266, 76), 10: (94, 82),
          11: (222, 44), 12: (56, 54), 13: (138, 62), 14: (176, 64), 15: (280, 20)}
PINS_A = {1: (168, 24), 2: (244, 18), 3: (122, 48), 4: (150, 84), 5: (258, 36),
          6: (202, 36), 7: (192, 50), 8: (180, 34), 9: (266, 76), 10: (94, 82),
          11: (222, 44), 12: (56, 54), 13: (138, 62), 14: (176, 64), 15: (280, 20)}

TIMELINE = [
    (2.00, "02:00", "Seoul court ruling", True),
    (2.35, "02:21", "Mackay M5.3 quake", False),
    (5.50, "05:30", "Rajya Sabha sits", True),
    (14.00, "14:00", "Katayama–Bessent call", False),
    (15.00, "15:00", "Huang Senate hearing", True),
    (20.23, "20:14", "Europa Clipper flyby", False),
]


def numbered(story, n):
    kick, head, body, src, st = story
    return ("%d · %s" % (n, kick), head, body, src, st)


def build(candidate):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------------- masthead ----------------
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.text((16, 8), "THE WORLD IN ONE DAY", font=F(SANS_B, 13), fill=(200, 170, 90))
    d.text((16, 24), "Thursday 3 December 2026", font=F(SERIF_B, 39),
           fill=(255, 255, 255))
    d.text((16, 66), "Kyiv counts 25 dead  ·  224 dead off Mauritania  ·  "
                     "Kim wraps up Beijing visit",
           font=F(SERIF_I, 15), fill=(215, 224, 238))
    if candidate == "B":
        stats = "35 DATED STORIES · 12 REGIONS · 15 DRAWN SCENES"
    else:
        stats = "31 STORIES · 10 REGIONS · 15 DRAWN SCENES"
    d.text((W - 16 - d.textlength(stats, font=F(SANS_B, 12)), 10), stats,
           font=F(SANS_B, 12), fill=(200, 170, 90))
    stats2 = "SOURCES + STATUS ON EVERY STORY · TIMES UTC"
    d.text((W - 16 - d.textlength(stats2, font=F(SANS_B, 11)), 27), stats2,
           font=F(SANS_B, 11), fill=(215, 224, 238))
    d.rectangle([0, 88, W, 92], fill=RED)

    # ---------------- numbers strip ----------------
    numbers = [
        ("25", "killed across Ukraine"),
        ("224", "dead off Mauritania; 171 saved"),
        ("2.05C", "November above pre-industrial"),
        ("850", "seats in India's expansion plan"),
        ("$95.53", "Brent crude, third day up"),
        ("161.47", "yen per dollar, 4-month high"),
    ]
    d.rectangle([0, 92, W, 124], fill=(236, 228, 208))
    d.text((16, 98), "THURSDAY\nIN NUMBERS", font=F(SANS_B, 10), fill=NAVY)
    cx = 118
    for big, small in numbers:
        d.text((cx, 95), big, font=F(SERIF_B, 21), fill=RED)
        d.text((cx, 117), small, font=F(SANS, 9), fill=(60, 56, 50))
        cx += 152

    # ---------------- day timeline ----------------
    if candidate == "B":
        d.rectangle([0, 124, W, 188], fill=NAVY)
        d.text((16, 129), "THE DAY IN UTC — THURSDAY 3 DECEMBER 2026",
               font=F(SANS_B, 11), fill=(200, 170, 90))
        note = "PROPORTIONAL · ALL TIMES UTC"
        d.text((W - 16 - d.textlength(note, font=F(SANS, 9)), 130), note,
               font=F(SANS, 9), fill=(180, 195, 215))
        ty = 164
        d.line([(36, ty), (988, ty)], fill=(200, 170, 90), width=2)
        d.text((36, ty + 6), "00:00", font=F(SANS, 8), fill=(150, 170, 195))
        d.text((988 - d.textlength("24:00", font=F(SANS, 8)), ty + 6), "24:00",
               font=F(SANS, 8), fill=(150, 170, 195))
        for t24, tlabel, label, above in TIMELINE:
            px = int(36 + (t24 / 24.0) * 952)
            d.ellipse([px - 5, ty - 5, px + 5, ty + 5], fill=(255, 255, 255))
            d.ellipse([px - 2, ty - 2, px + 2, ty + 2], fill=RED)
            tw = d.textlength(tlabel, font=F(SANS_B, 10))
            lw = d.textlength(label, font=F(SANS, 10))
            sx = px - (tw + 4 + lw) / 2
            ly = ty - 16 if above else ty + 6
            d.text((sx, ly), tlabel, font=F(SANS_B, 10), fill=(255, 255, 255))
            d.text((sx + tw + 4, ly), label, font=F(SANS, 10),
                   fill=(205, 216, 232))
        hero_y = 196
    else:
        d.rectangle([0, 124, W, 148], fill=NAVY)
        tl = ("02:00 Seoul court ruling   ·   02:21 Mackay M5.3 quake   ·   "
              "05:30 Rajya Sabha sits   ·   14:00 Katayama–Bessent yen call   ·   "
              "15:00 Huang Senate hearing   ·   20:14 Europa Clipper flyby")
        d.text((16, 131), tl, font=F(SANS_B, 11), fill=(255, 255, 255))
        hero_y = 156

    # ---------------- heroes ----------------
    cols3 = [(16, 328), (348, 328), (680, 328)]
    if candidate == "B":
        heroes = [
            (scene_kyiv, "25 DEAD", KYIV),
            (scene_boat, "224 DEAD", BOAT),
            (scene_climate, "+2.05C", CLIMATE),
        ]
        hero_scene_h = 88
    else:
        heroes = [
            (scene_kyiv, "25 DEAD", KYIV),
            (scene_train, "BEIJING VISIT ENDS", TRAIN_A),
            (scene_boat, "224 DEAD", BOAT),
        ]
        hero_scene_h = 112
    hero_bottom = hero_y
    for (x, w), (fn, bg, story) in zip(cols3, heroes):
        fn(d, x, hero_y, w, hero_scene_h)
        bw = int(d.textlength(bg, font=F(SANS_B, 14))) + 16
        badge(d, x + w - 8 - bw, hero_y + hero_scene_h - 28, bg)
        kick, head, body, src, st = story
        if candidate == "A" and story is BOAT:
            kick = "3 · WEST AFRICA — MIGRATION"
        end_y = story_text(d, x, hero_y + hero_scene_h + 8, w, kick, head,
                           body, src, st, hsize=20, bsize=12, body_lines=3)
        hero_bottom = max(hero_bottom, end_y)
    d.line([(340, hero_y), (340, hero_bottom)], fill=RULE, width=1)
    d.line([(672, hero_y), (672, hero_bottom)], fill=RULE, width=1)

    # ---------------- card rows ----------------
    card_scene_h = 60 if candidate == "B" else 66

    def card_row(y, items):
        w = 190
        end = y
        for i, (fn, story) in enumerate(items):
            x = 16 + i * 200
            fn(d, x, y, w, card_scene_h)
            kick, head, body, src, st = story
            end = max(end, story_text(d, x, y + card_scene_h + 6, w, kick,
                                      head, body, src, st, hsize=15,
                                      bsize=11, body_lines=2))
        return end

    row_a_y = hero_bottom + 8
    if candidate == "B":
        row_a = [
            (scene_train, numbered(TRAIN_B, 4)),
            (scene_court, numbered(COURT, 5)),
            (scene_tanker, numbered(TANKER, 6)),
            (scene_tower, numbered(TOWER, 7)),
            (scene_tents, numbered(TENTS, 8)),
        ]
    else:
        row_a = [
            (scene_climate, ("4 · WORLD — CLIMATE", CLIMATE[1],
                             "Copernicus: +2.05C vs pre-industrial; "
                             "15 days at or above 2C.",
                             CLIMATE[3], CLIMATE[4])),
            (scene_court, numbered(COURT, 5)),
            (scene_tanker, numbered(TANKER, 6)),
            (scene_tower, numbered(TOWER, 7)),
            (scene_tents, numbered(TENTS, 8)),
        ]
    row_a_end = card_row(row_a_y, row_a)
    row_b_y = row_a_end + 8
    d.line([(16, row_b_y - 6), (W - 16, row_b_y - 6)], fill=RULE, width=1)
    row_b = [
        (scene_quake, numbered(QUAKE, 9)),
        (scene_clipper, numbered(CLIPPER, 10)),
        (scene_parliament, numbered(PARLIAMENT, 11)),
        (scene_armored, numbered(ARMORED, 12)),
        (scene_village, numbered(VILLAGE, 13)),
    ]
    row_b_end = card_row(row_b_y, row_b)

    # ---------------- wide cards ----------------
    wide_y = row_b_end + 8
    d.line([(16, wide_y - 6), (W - 16, wide_y - 6)], fill=RULE, width=1)
    scene_famine(d, 16, wide_y, 200, 72)
    fk, fh, fb, fs, fst = numbered(FAMINE, 14)
    wide_end = story_text(d, 224, wide_y, 432, fk, fh, fb, fs, fst,
                          hsize=15, bsize=11, body_lines=2)
    d.line([(664, wide_y), (664, wide_y + 80)], fill=RULE, width=1)
    scene_yen(d, 680, wide_y, 150, 72)
    yk, yh, yb, ys, yst = numbered(YEN, 15)
    wide_end = max(wide_end, story_text(d, 838, wide_y, 170, yk, yh, yb,
                                        ys, yst, hsize=15, bsize=11,
                                        body_lines=2))

    # ---------------- bottom: map + also-list ----------------
    bot_y = wide_end + 10
    d.line([(16, bot_y - 6), (W - 16, bot_y - 6)], fill=RULE, width=1)
    mx, my, mw = 16, bot_y + 16, 300
    mh = 76 if candidate == "B" else 84
    d.text((mx, bot_y), "WHERE IT HAPPENED — PINS 1–15", font=F(SANS_B, 10),
           fill=NAVY)
    d.rectangle([mx, my, mx + mw, my + mh], fill=(214, 226, 232),
                outline=(150, 160, 170), width=1)
    land_c = (170, 186, 160)

    def land(pts):
        d.polygon([(mx + px, my + py * mh // 100) for px, py in pts], fill=land_c)

    land([(18, 20), (70, 12), (95, 22), (80, 42), (52, 50), (26, 40)])
    land([(62, 54), (88, 56), (92, 78), (74, 92), (60, 70)])
    land([(128, 14), (168, 10), (182, 22), (160, 32), (132, 28)])
    land([(132, 36), (176, 34), (190, 56), (168, 80), (140, 66), (130, 48)])
    land([(184, 12), (262, 8), (284, 26), (252, 44), (196, 34), (182, 24)])
    land([(238, 70), (272, 66), (282, 82), (250, 90), (238, 80)])
    pins = PINS_B if candidate == "B" else PINS_A
    for n, (px, py) in pins.items():
        py = py * mh // 100
        d.ellipse([mx + px - 8, my + py - 8, mx + px + 8, my + py + 8], fill=RED)
        lbl = str(n)
        d.text((mx + px - d.textlength(lbl, font=F(SANS_B, 9)) / 2, my + py - 6),
               lbl, font=F(SANS_B, 9), fill=(255, 255, 255))
    d.text((mx, my + mh + 4), "Pin 3 is global (climate); pin 10 flies tonight.",
           font=F(SANS, 9), fill=MUTED)
    d.text((mx, my + mh + 15),
           "OFFICIAL authority · CONFIRMED 2+ outlets · REPORTED one ·",
           font=F(SANS, 8), fill=MUTED)
    d.text((mx, my + mh + 24), "CLAIM one side's word · DUE scheduled today.",
           font=F(SANS, 8), fill=MUTED)

    also = ALSO_B if candidate == "B" else ALSO_A
    last = 35 if candidate == "B" else 31
    ax = 332
    d.text((ax, bot_y), "AND ALSO — STORIES 16–%d" % last, font=F(SANS_B, 11),
           fill=NAVY)
    d.text((ax + 215, bot_y + 1), "every item names its source",
           font=F(SANS, 9), fill=MUTED)
    half = (len(also) + 1) // 2
    col_w = 332
    pitch = 10.5 if candidate == "B" else 12
    for i, item in enumerate(also):
        col = 0 if i < half else 1
        row = i if i < half else i - half
        x = ax + col * (col_w + 12)
        y = bot_y + 16 + row * pitch
        num, rest = item.split(" ", 1)
        d.text((x, y), num, font=F(SANS_B, 10), fill=RED)
        d.text((x + 24, y), rest, font=F(SANS, 10), fill=(50, 46, 42))

    # date-check strip across the full width at the foot of the page
    dy = 1004
    d.line([(16, dy - 4), (W - 16, dy - 4)], fill=RULE, width=1)
    d.text((16, dy),
           "DATE CHECK — Every story above happened, was confirmed or first reported Thu 3 Dec 2026; scenes are drawn, not photographs.",
           font=F(SANS, 8), fill=MUTED)
    d.text((16, dy + 11),
           "Not 3 Dec: Buffett died 1 Dec · Lebanon report 1 Dec · Huang closed-door 1 Dec (Senate today) · Ukraine strikes fell 2 Dec, count of 25 confirmed 3 Dec.",
           font=F(SANS, 8), fill=MUTED)
    return img


def save(img, path):
    img.save(path, optimize=True)
    import os
    size = os.path.getsize(path)
    if size > 1024 * 1024:
        img.quantize(colors=256, dither=Image.Dither.FLOYDSTEINBERG).save(
            path, optimize=True)
        size = os.path.getsize(path)
    print("saved %s %s %d bytes" % (path, img.size, size))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "candidates":
        for cand in ("A", "B"):
            im = build(cand)
            save(im, "/tmp/cand%s.png" % cand)
            im.resize((300, 300), Image.LANCZOS).save("/tmp/cand%s-300.png" % cand)
            print("saved /tmp/cand%s-300.png" % cand)
    else:
        save(build(CHOSEN), "entry.png")

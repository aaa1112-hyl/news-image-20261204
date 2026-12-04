#!/usr/bin/env python3
"""Draw a newspaper front page for Friday 4 December 2026.

Everything is drawn in code with Pillow: no photos, no external assets,
no network access. Output: entry.png, 1024x1024.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (248, 243, 230)
INK = (24, 24, 24)
RED = (163, 22, 33)
GREY = (90, 86, 76)
RULE = (60, 56, 48)
SKY = (176, 214, 235)
WATER = (38, 110, 160)
WATER_DK = (20, 78, 122)
SUN = (232, 148, 42)
GREEN = (46, 125, 70)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, fill=INK, leading=None):
    x, y = xy
    lh = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- scene art
def draw_flood_scene(d, x0, y0, x1, y1):
    """Rain, rising water, rooftops and a rescue boat."""
    d.rectangle([x0, y0, x1, y1], fill=SKY, outline=RULE, width=2)
    # clouds
    for cx, cy, r in [(x0 + 60, y0 + 28, 26), (x0 + 130, y0 + 20, 32),
                      (x0 + 300, y0 + 26, 28), (x0 + 360, y0 + 18, 22)]:
        d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=(235, 238, 240))
    # rain
    for i in range(46):
        rx = x0 + 12 + (i * 37) % (x1 - x0 - 24)
        ry = y0 + 48 + (i * 53) % 90
        d.line([(rx, ry), (rx - 5, ry + 13)], fill=(120, 150, 175), width=2)
    # hills
    d.polygon([(x0, y1 - 118), (x0 + 120, y1 - 178), (x0 + 240, y1 - 118)],
              fill=(96, 140, 96))
    d.polygon([(x0 + 190, y1 - 118), (x0 + 320, y1 - 172), (x1, y1 - 118)],
              fill=(80, 124, 84))
    # houses half-submerged, tilted
    for hx, tilt in [(x0 + 36, -8), (x0 + 170, 7), (x0 + 300, -5)]:
        d.polygon([(hx, y1 - 118), (hx + 52, y1 - 118 + tilt),
                   (hx + 52, y1 - 62), (hx, y1 - 62)], fill=(196, 120, 70))
        d.polygon([(hx - 8, y1 - 116), (hx + 26, y1 - 148),
                   (hx + 60, y1 - 116)], fill=(140, 44, 34))
    # flood water
    d.rectangle([x0, y1 - 62, x1, y1], fill=WATER)
    for wy in (y1 - 44, y1 - 26, y1 - 10):
        for wx in range(x0 + 8, x1 - 30, 46):
            d.arc([wx, wy - 7, wx + 34, wy + 7], 0, 180, fill=(210, 232, 244), width=3)
    # rescue boat with two people
    bx, by = x0 + 210, y1 - 58
    d.polygon([(bx, by), (bx + 130, by), (bx + 112, by + 22), (bx + 16, by + 22)],
              fill=(196, 84, 32), outline=RULE)
    d.line([(bx + 66, by), (bx + 66, by - 34)], fill=RULE, width=3)
    d.polygon([(bx + 66, by - 34), (bx + 96, by - 8), (bx + 66, by - 8)],
              fill=(240, 240, 235))
    for px in (bx + 30, bx + 92):
        d.ellipse([px - 8, by - 16, px + 8, by], fill=(250, 210, 170))
        d.ellipse([px - 6, by - 26, px + 6, by - 14], fill=(60, 40, 30))


def draw_sun_waves(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(253, 238, 205), outline=RULE, width=2)
    cx, cy = (x0 + x1) // 2, y0 + 34
    for ang in range(0, 360, 30):
        import math
        r1, r2 = 26, 36
        a = math.radians(ang)
        d.line([(cx + r1 * math.cos(a), cy + r1 * math.sin(a)),
                (cx + r2 * math.cos(a), cy + r2 * math.sin(a))],
               fill=SUN, width=3)
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=SUN, outline=(190, 110, 20), width=2)
    for wy in (y1 - 34, y1 - 18):
        for wx in range(x0 + 6, x1 - 26, 34):
            d.arc([wx, wy - 6, wx + 28, wy + 6], 0, 180, fill=WATER_DK, width=3)
    d.rectangle([x0 + 12, y1 - 48, x0 + 48, y1 - 36], fill=RED)
    d.rectangle([x0 + 12, y1 - 48, x0 + 48, y1 - 43], fill=(255, 255, 255))
    d.text((x0 + 54, y1 - 50), "+3.7 C", font=font(SANS_B, 15), fill=RED)


def draw_parliament(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(238, 232, 214), outline=RULE, width=2)
    cx = (x0 + x1) // 2
    d.rectangle([x0 + 14, y1 - 26, x1 - 14, y1 - 14], fill=(120, 90, 60))
    d.rectangle([x0 + 22, y1 - 58, x1 - 22, y1 - 26], fill=(196, 164, 120))
    for i in range(5):
        px = x0 + 30 + i * 20
        d.rectangle([px, y1 - 54, px + 9, y1 - 28], fill=(250, 244, 228))
    d.pieslice([cx - 34, y1 - 96, cx + 34, y1 - 52], 180, 360, fill=(150, 60, 50))
    d.rectangle([cx - 2, y1 - 108, cx + 2, y1 - 96], fill=RULE, width=3)
    d.ellipse([cx - 5, y1 - 116, cx + 5, y1 - 106], fill=(220, 180, 60))


def draw_capitol(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(226, 232, 240), outline=RULE, width=2)
    cx = (x0 + x1) // 2
    d.rectangle([x0 + 14, y1 - 24, x1 - 14, y1 - 12], fill=(90, 100, 116))
    d.rectangle([x0 + 22, y1 - 52, x1 - 22, y1 - 24], fill=(200, 206, 214))
    for i in range(4):
        px = x0 + 32 + i * 22
        d.rectangle([px, y1 - 48, px + 9, y1 - 26], fill=(245, 245, 240))
    d.pieslice([cx - 26, y1 - 84, cx + 26, y1 - 48], 180, 360, fill=(245, 245, 240),
               outline=RULE)
    # document
    d.rectangle([x1 - 46, y0 + 10, x1 - 14, y0 + 42], fill=(255, 255, 255),
                outline=RULE, width=2)
    for i, ly in enumerate((y0 + 18, y0 + 25, y0 + 32)):
        d.line([(x1 - 40, ly), (x1 - 20, ly)], fill=INK, width=2)


def draw_dove(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(240, 228, 200), outline=RULE, width=2)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + 6
    d.ellipse([cx - 34, cy - 12, cx + 30, cy + 16], fill=(255, 255, 255), outline=RULE)
    d.ellipse([cx + 18, cy - 22, cx + 38, cy - 4], fill=(255, 255, 255), outline=RULE)
    d.polygon([(cx + 36, cy - 18), (cx + 46, cy - 14), (cx + 36, cy - 10)],
              fill=(232, 148, 42))
    d.ellipse([cx + 28, cy - 19, cx + 32, cy - 15], fill=INK)
    d.arc([cx - 44, cy - 40, cx + 6, cy + 4], 200, 330, fill=(255, 255, 255), width=9)
    d.line([(cx - 40, cy + 16), (cx - 52, cy + 30)], fill=(255, 255, 255), width=6)
    d.line([(cx - 30, cy + 16), (cx - 38, cy + 32)], fill=(255, 255, 255), width=6)
    # olive branch
    d.line([(x0 + 12, y1 - 12), (x0 + 44, y1 - 30)], fill=GREEN, width=3)
    for ox, oy in [(x0 + 20, y1 - 16), (x0 + 30, y1 - 22), (x0 + 38, y1 - 26)]:
        d.ellipse([ox - 5, oy - 3, ox + 5, oy + 3], fill=GREEN)


def draw_handshake(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(232, 238, 232), outline=RULE, width=2)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    # two sleeves meeting
    d.polygon([(x0 + 8, y0 + 22), (cx - 8, cy - 6), (cx - 2, cy + 10), (x0 + 8, y0 + 48)],
              fill=(40, 70, 130))
    d.polygon([(x1 - 8, y0 + 22), (cx + 8, cy - 6), (cx + 2, cy + 10), (x1 - 8, y0 + 48)],
              fill=(150, 50, 45))
    d.ellipse([cx - 26, cy - 12, cx + 26, cy + 22], fill=(250, 210, 170), outline=RULE)
    d.arc([cx - 26, cy - 12, cx + 26, cy + 22], 300, 60, fill=RULE, width=2)
    for i in range(3):
        d.line([(cx - 14 + i * 12, cy + 4), (cx - 14 + i * 12, cy + 18)],
               fill=RULE, width=2)
    # small flags
    d.line([(x0 + 16, y1 - 40), (x0 + 16, y1 - 12)], fill=RULE, width=2)
    d.rectangle([x0 + 16, y1 - 40, x0 + 40, y1 - 28], fill=(40, 70, 130))
    d.line([(x1 - 16, y1 - 40), (x1 - 16, y1 - 12)], fill=RULE, width=2)
    d.rectangle([x1 - 40, y1 - 40, x1 - 16, y1 - 28], fill=(232, 180, 40))


def draw_quake(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(238, 230, 214), outline=RULE, width=2)
    gy = y1 - 34
    d.rectangle([x0, gy, x1, y1], fill=(170, 140, 100))
    # cracked ground line
    pts = [(x0 + 6, gy - 6), (x0 + 30, gy - 14), (x0 + 52, gy - 4),
           (x0 + 74, gy - 16), (x0 + 96, gy - 6), (x1 - 6, gy - 10)]
    d.line(pts, fill=RULE, width=3)
    d.line([(x0 + 52, gy - 4), (x0 + 58, gy + 12)], fill=RULE, width=2)
    # tilted buildings
    d.polygon([(x0 + 12, gy - 44), (x0 + 40, gy - 52), (x0 + 44, gy - 6),
               (x0 + 16, gy - 2)], fill=(150, 90, 70))
    d.polygon([(x0 + 62, gy - 58), (x0 + 92, gy - 50), (x0 + 88, gy - 6),
               (x0 + 58, gy - 8)], fill=(110, 120, 130))
    for wx, wy in [(x0 + 22, gy - 34), (x0 + 70, gy - 40)]:
        d.rectangle([wx, wy, wx + 7, wy + 7], fill=(250, 240, 200))
    # seismograph trace
    d.line([(x0 + 8, y0 + 16), (x0 + 26, y0 + 16), (x0 + 34, y0 + 8),
            (x0 + 42, y0 + 26), (x0 + 50, y0 + 12), (x0 + 60, y0 + 22),
            (x0 + 72, y0 + 16), (x1 - 8, y0 + 16)], fill=RED, width=2)


def draw_chess(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(245, 240, 228), outline=RULE, width=2)
    s = 10
    bx, by = x0 + 10, y0 + 4
    for r in range(8):
        for c in range(8):
            col = (240, 228, 200) if (r + c) % 2 == 0 else (90, 70, 55)
            d.rectangle([bx + c * s, by + r * s, bx + (c + 1) * s, by + (r + 1) * s],
                        fill=col)
    # a few pieces as dots with crowns
    for (r, c, col) in [(0, 4, INK), (1, 3, INK), (6, 5, (255, 255, 255)),
                        (7, 3, (255, 255, 255)), (3, 4, INK), (4, 2, (255, 255, 255))]:
        px, py = bx + c * s + s // 2, by + r * s + s // 2
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=col, outline=RULE)
        d.text((px - 2, py - 6), "K" if (r, c) in [(0, 4), (7, 3)] else "P",
               font=font(SANS_B, 7), fill=(RED if col == INK else INK))


# ------------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    X1 = W - M

    # masthead
    rule(d, M, 26, X1, 3)
    d.text((W // 2, 34), "THE WORLD IN ONE IMAGE",
           font=font(SERIF, 52), fill=INK, anchor="ma")
    rule(d, M, 100, X1, 3)
    rule(d, M, 106, X1, 1)

    # dateline
    d.text((M, 116), "FRIDAY, 4 DECEMBER 2026",
           font=font(SANS_B, 17), fill=RED)
    d.text((X1, 116), "EIGHT STORIES  •  ONE PAGE",
           font=font(SANS_B, 17), fill=INK, anchor="ra")

    # ---- lead story
    ly = 146
    lead_h = 272
    d.text((M, ly), "SUMATRA FLOODS  •  LEAD STORY",
           font=font(SANS_B, 15), fill=RED)
    head = font(SERIF, 33)
    y = ly + 26
    for line in wrap(d, "Flood Toll Passes 800 in Sumatra as Rescuers Reach Cut-Off Towns",
                     head, 520):
        d.text((M, y), line, font=head, fill=INK)
        y += 40
    y += 4
    y = para(d, (M, y),
             "Cyclone Senyar's floods and landslides have killed 811 people "
             "across Aceh, North Sumatra and West Sumatra, with 623 still "
             "missing. Aid is racing to villages cut off by water and mud.",
             font(SANS, 17), 520)
    d.text((M, y + 8), "Source: Indonesia's disaster agency BNPB",
           font=font(SANS, 13), fill=GREY)
    draw_flood_scene(d, 580, ly, X1, ly + lead_h)
    rule(d, M, ly + lead_h + 14, X1, 2)

    # ---- grid of six stories
    stories = [
        ("CLIMATE", "Strongest El Niño on Record to Peak",
         "The UN weather agency says the 2026-27 El Niño, the strongest "
         "since 1950, will peak in December-January and run well into 2027.",
         draw_sun_waves),
        ("INDIA", "India Passes Women's Quota Bill",
         "Parliament clears a package reserving a third of seats for women "
         "and expanding the Lok Sabha to 850. States must now ratify it.",
         draw_parliament),
        ("UNITED STATES", "Senate Sends Epstein Files Bill to Trump",
         "The Senate unanimously passes a second transparency bill letting "
         "victims and states sue for withheld files. The House backed it 419-4.",
         draw_capitol),
        ("SUDAN", "UAE Quits Sudan Peace Group",
         "Abu Dhabi leaves the four-nation Quad mediating Sudan's war, "
         "citing a lack of consensus on a ceasefire and civilian rule.",
         draw_dove),
        ("UKRAINE", "US Envoys Meet Putin as Talks Stall",
         "Witkoff and Kushner hold Kremlin talks after Abu Dhabi negotiations "
         "end without a breakthrough. Kyiv still sees a window this year.",
         draw_handshake),
        ("TURKEY", "Quake Shakes Central Turkey",
         "A magnitude 5.5 earthquake strikes Çorum province and is felt in "
         "Ankara. Homes are damaged; no deaths are reported.",
         draw_quake),
    ]
    gx, gy = M, ly + lead_h + 30
    cw, ch = (X1 - M - 20) // 2, 132
    for i, (kick, title, body, art) in enumerate(stories):
        cx = gx + (i % 2) * (cw + 20)
        cy = gy + (i // 2) * (ch + 12)
        art(d, cx, cy, cx + 118, cy + 104)
        tx = cx + 130
        d.text((tx, cy + 2), kick, font=font(SANS_B, 13), fill=RED)
        ty = cy + 22
        for line in wrap(d, title, font(SERIF, 19), cw - 130):
            d.text((tx, ty), line, font=font(SERIF, 19), fill=INK)
            ty += 24
        para(d, (tx, ty + 2), body, font(SANS, 14), cw - 130, leading=18)
        if i % 2 == 0:
            d.line([(cx + cw + 10, cy), (cx + cw + 10, cy + ch - 8)],
                   fill=(200, 192, 172), width=1)

    # ---- bottom strip: chess
    by = gy + 3 * ch + 2 * 12 + 16
    rule(d, M, by, X1, 2)
    draw_chess(d, M, by + 12, M + 108, by + 100)
    tx = M + 122
    d.text((tx, by + 14), "SPORT  •  CHESS", font=font(SANS_B, 13), fill=RED)
    d.text((tx, by + 34), "Gukesh Stops the Slide in Geneva",
           font=font(SERIF, 22), fill=INK)
    para(d, (tx, by + 64),
         "The world champion draws Game 7 in 48 moves; Sindarov still leads "
         "4.5-2.5 at the halfway mark of the title match.",
         font(SANS, 15), X1 - tx, leading=20)

    # footer
    fy = H - 14
    rule(d, M, fy - 12, X1, 1)
    d.text((M, fy), "Drawn entirely in code  •  Sources: Xinhua, Reuters, AP, WMO, The Hindu",
           font=font(SANS, 11), fill=GREY)
    d.text((X1, fy), "make.fun  •  news-image-20261204",
           font=font(SANS, 11), fill=GREY, anchor="ra")

    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()

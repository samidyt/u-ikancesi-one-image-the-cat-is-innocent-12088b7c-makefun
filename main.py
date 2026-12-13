#!/usr/bin/env python3
"""One Image: The Cat Is Innocent — make.fun bounty entry.

Draws a single-frame joke, procedurally, with Pillow only:
a perfectly composed orange tabby sits primly, paws neatly together,
wide innocent eyes — wearing a big white frosting moustache and a
dollop of frosting on one ear — beside a birthday cake with a chunk
bitten out of it and one candle tipped over. The moustache IS the
confession; the cake is the crime scene. No caption needed.

Deterministic, self-contained, no network, no external files.
Writes /output/entry.png (1024x1024, well under 1 MiB).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image, ImageDraw  # noqa: E402

S = 2                      # supersample factor (draw at 2048, downscale)
W, H = 1024, 1024
OUT = "/output/entry.png"

# --- palette ---------------------------------------------------------------
CREAM   = (247, 232, 201)  # wall
CREAM_D = (238, 219, 180)
FLOOR   = (214, 164, 102)  # wooden floor
FLOOR_D = (196, 146, 86)
RUG     = (232, 178, 168)  # soft rose rug
RUG_D   = (222, 160, 150)
ORANGE  = (232, 145, 58)   # tabby coat
ORANGE_D = (214, 120, 40)  # stripes / shading
ORANGE_L = (244, 176, 96)  # light chest
MUZZLE  = (250, 226, 190)
PINK    = (238, 130, 140)  # nose / inner ear / cake
CAKE    = (245, 178, 196)  # cake frosting
SPONGE  = (250, 214, 130)  # cake interior
WHITE   = (255, 255, 255)
FROST   = (255, 252, 246)  # frosting
GREEN   = (96, 150, 84)    # eyes
DARK    = (58, 40, 30)     # outlines / pupils
PLATE   = (255, 255, 255)
BLUE    = (110, 170, 210)
YELLOW  = (250, 205, 80)
RED     = (226, 84, 84)


def canvas():
    img = Image.new("RGB", (W * S, H * S), CREAM)
    return img, ImageDraw.Draw(img, "RGBA")


def ell(d, box, fill=None, outline=None, width=1):
    d.ellipse([v * S for v in box], fill=fill, outline=outline, width=width * S)


def poly(d, pts, fill=None, outline=None):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill, outline=outline)


def rrect(d, box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle([v * S for v in box], radius=rad * S,
                        fill=fill, outline=outline, width=width * S)


def line(d, pts, fill, width=1):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S)


def arc(d, box, start, end, fill, width=1):
    d.arc([v * S for v in box], start, end, fill=fill, width=width * S)


def draw_background(d):
    # wall + soft light patch
    ell(d, (640, -140, 1180, 320), fill=(250, 240, 214))
    # floor
    poly(d, [(0, 780), (1024, 780), (1024, 1024), (0, 1024)], fill=FLOOR)
    line(d, [(0, 812), (1024, 812)], fill=FLOOR_D, width=3)
    line(d, [(0, 880), (1024, 880)], fill=FLOOR_D, width=3)
    line(d, [(0, 956), (1024, 956)], fill=FLOOR_D, width=3)
    # rug under the cat
    ell(d, (120, 830, 700, 990), fill=RUG)
    ell(d, (150, 848, 670, 972), fill=RUG_D)


def draw_tail(d):
    # thick tail curled up the cat's left side, striped — drawn as a
    # chain of overlapping circles along a curve, base hidden by body
    path = [(300, 890), (230, 895), (175, 865), (145, 810),
            (140, 745), (160, 690), (195, 655)]
    for i in range(len(path) - 1):
        x0, y0 = path[i]
        x1, y1 = path[i + 1]
        for t in range(0, 11):
            x = x0 + (x1 - x0) * t / 10
            y = y0 + (y1 - y0) * t / 10
            ell(d, (x - 27, y - 27, x + 27, y + 27), fill=ORANGE)
    # stripes along the tail
    for (x, y) in ((170, 855), (145, 780), (165, 700)):
        ell(d, (x - 28, y - 12, x + 28, y + 12), fill=ORANGE_D)
    # pale tail tip
    ell(d, (168, 628, 222, 682), fill=MUZZLE)


def draw_body(d):
    # sitting body: big rounded torso
    ell(d, (215, 520, 655, 905), fill=ORANGE)
    # belly / chest patch
    ell(d, (330, 600, 540, 900), fill=ORANGE_L)
    # back stripes
    arc(d, (230, 560, 420, 760), start=200, end=330, fill=ORANGE_D, width=16)
    arc(d, (250, 640, 430, 830), start=200, end=330, fill=ORANGE_D, width=16)
    # hind paw peeking at the side
    ell(d, (585, 830, 675, 895), fill=ORANGE)
    ell(d, (600, 845, 660, 880), fill=MUZZLE)


def draw_paws(d):
    # two front paws, neatly together — the picture of innocence
    ell(d, (330, 800, 425, 905), fill=ORANGE)
    ell(d, (445, 800, 540, 905), fill=ORANGE)
    # toe lines
    line(d, [(378, 845), (378, 895)], fill=ORANGE_D, width=4)
    line(d, [(492, 845), (492, 895)], fill=ORANGE_D, width=4)
    # a smear of frosting on the left paw — evidence, part two
    ell(d, (345, 815, 395, 845), fill=FROST)


def draw_head(d):
    # ears
    poly(d, [(300, 300), (330, 170), (420, 265)], fill=ORANGE)
    poly(d, [(320, 280), (338, 205), (395, 258)], fill=PINK)
    poly(d, [(560, 265), (600, 170), (630, 300)], fill=ORANGE)
    poly(d, [(570, 258), (592, 205), (612, 280)], fill=PINK)
    # frosting dollop sitting ON the right ear tip — the cat didn't notice
    ell(d, (582, 178, 638, 228), fill=FROST)
    ell(d, (596, 214, 624, 246), fill=FROST)  # drip running down the ear
    # head
    ell(d, (255, 230, 675, 590), fill=ORANGE)
    # forehead stripes
    arc(d, (390, 235, 470, 330), start=250, end=290, fill=ORANGE_D, width=12)
    arc(d, (460, 235, 540, 330), start=250, end=290, fill=ORANGE_D, width=12)
    # cheek stripes
    arc(d, (255, 380, 350, 500), start=120, end=200, fill=ORANGE_D, width=10)
    arc(d, (580, 380, 675, 500), start=340, end=60, fill=ORANGE_D, width=10)
    # muzzle
    ell(d, (330, 430, 600, 560), fill=MUZZLE)
    # eyes: wide, round, looking up and to the side — "who, me?"
    ell(d, (330, 320, 425, 415), fill=WHITE)
    ell(d, (505, 320, 600, 415), fill=WHITE)
    ell(d, (352, 335, 408, 395), fill=GREEN)
    ell(d, (522, 335, 578, 395), fill=GREEN)
    ell(d, (362, 345, 392, 380), fill=DARK)   # pupils shifted up-left
    ell(d, (532, 345, 562, 380), fill=DARK)
    ell(d, (352, 340, 368, 358), fill=WHITE)  # eye shine
    ell(d, (522, 340, 538, 358), fill=WHITE)
    # raised innocent brows
    arc(d, (325, 295, 430, 360), start=200, end=340, fill=DARK, width=7)
    arc(d, (500, 295, 605, 360), start=200, end=340, fill=DARK, width=7)
    # nose + mouth
    poly(d, [(448, 445), (482, 445), (465, 470)], fill=PINK)
    arc(d, (430, 465, 465, 500), start=0, end=180, fill=DARK, width=5)
    arc(d, (465, 465, 500, 500), start=0, end=180, fill=DARK, width=5)
    # whiskers
    for y0, y1 in ((455, 440), (480, 480), (505, 520)):
        line(d, [(300, y0), (210, y1)], fill=(120, 100, 85), width=4)
        line(d, [(630, y0), (720, y1)], fill=(120, 100, 85), width=4)


def draw_moustache(d):
    # THE clue: a big white frosting moustache across the muzzle,
    # swooping outward, with a drip — impossible to miss at any size.
    # left swoop (wider, for thumbnail punch)
    ell(d, (325, 470, 460, 520), fill=FROST)
    ell(d, (288, 458, 395, 505), fill=FROST)
    ell(d, (272, 478, 335, 522), fill=FROST)
    # right swoop
    ell(d, (470, 470, 605, 520), fill=FROST)
    ell(d, (535, 458, 642, 505), fill=FROST)
    ell(d, (595, 478, 658, 522), fill=FROST)
    # centre knot under the nose + a drip
    ell(d, (440, 475, 490, 515), fill=FROST)
    ell(d, (455, 505, 475, 545), fill=FROST)
    ell(d, (450, 540, 480, 560), fill=FROST)


def draw_cake(d):
    # plate
    ell(d, (700, 845, 990, 925), fill=PLATE)
    ell(d, (715, 852, 975, 912), fill=(235, 235, 235))
    # cake body (pink frosting, sponge showing where the bite went)
    rrect(d, (735, 730, 955, 860), 26, fill=CAKE)
    # bitten wedge: a chunk missing from the front-left corner
    poly(d, [(735, 790), (800, 760), (815, 860), (735, 860)], fill=SPONGE)
    ell(d, (745, 775, 800, 830), fill=SPONGE)
    # frosting top + drips
    rrect(d, (735, 730, 955, 775), 22, fill=FROST)
    ell(d, (760, 755, 790, 800), fill=FROST)
    ell(d, (850, 760, 880, 815), fill=FROST)
    ell(d, (920, 755, 945, 795), fill=FROST)
    # sprinkles
    for (x, y, c) in ((780, 745, RED), (830, 740, BLUE), (880, 748, YELLOW),
                      (910, 742, GREEN), (805, 752, BLUE), (860, 742, RED)):
        line(d, [(x, y), (x + 12, y + 5)], fill=c, width=6)
    # one candle, tipped over on the plate — the scene of the crime
    poly(d, [(880, 880), (960, 860), (968, 878), (888, 898)], fill=(120, 200, 220))
    ell(d, (958, 858, 976, 884), fill=YELLOW)  # candle tip / wick end
    # frosting smears on the plate + crumbs from the bitten chunk
    ell(d, (720, 870, 760, 895), fill=FROST)
    ell(d, (930, 890, 970, 910), fill=FROST)
    ell(d, (745, 885, 762, 900), fill=SPONGE)
    ell(d, (775, 895, 790, 908), fill=SPONGE)
    ell(d, (700, 895, 714, 908), fill=CAKE)
    # a frosting trail on the floor leading from cake to cat
    ell(d, (660, 905, 700, 925), fill=FROST)
    ell(d, (620, 920, 655, 938), fill=FROST)


def main():
    img, d = canvas()
    draw_background(d)
    draw_tail(d)
    draw_body(d)
    draw_paws(d)
    draw_head(d)
    draw_moustache(d)
    draw_cake(d)
    img = img.resize((W, H), Image.LANCZOS)
    os.makedirs("/output", exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {W}x{H}")


if __name__ == "__main__":
    main()

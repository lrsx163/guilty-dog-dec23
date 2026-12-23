#!/usr/bin/env python3
"""Draw 'The Cat Did It' - a guilty dog beside a ruined Christmas dinner.

Rendered locally with PIL at 4x and downscaled for smooth edges.
The committed entry.png is what main.py ships to /output/entry.png.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 4
W = H = 1024
random.seed(1225)

img = Image.new("RGB", (W * S, H * S), (58, 32, 38))
d = ImageDraw.Draw(img, "RGBA")


def X(v):
    return v * S


def box(x0, y0, x1, y1):
    return [X(x0), X(y0), X(x1), X(y1)]


def ell(x0, y0, x1, y1, **kw):
    d.ellipse(box(x0, y0, x1, y1), **kw)


def poly(points, **kw):
    d.polygon([(X(x), X(y)) for x, y in points], **kw)


def line(points, fill, width=4):
    d.line([(X(x), X(y)) for x, y in points], fill=fill, width=int(width * S), joint="curve")


def rrect(x0, y0, x1, y1, r, **kw):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=X(r), **kw)


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", int(size * S))


INK = (62, 34, 24, 255)
CREAM = (255, 244, 214, 255)
GOLD = (232, 164, 76, 255)
GOLD_D = (196, 118, 44, 255)
GOLD_L = (250, 205, 130, 255)
RED = (190, 32, 42, 255)
CRAN = (165, 18, 48, 255)
GREEN = (28, 105, 58, 255)
GREEN_D = (16, 72, 42, 255)


# ---- room: warm wall, floor, garland, tree, window light ----
for y in range(H):
    t = y / H
    d.line([(0, X(y)), (X(W), X(y))],
           fill=(int(96 - 34 * t), int(44 - 12 * t), int(48 - 8 * t), 255))
poly([(0, 820), (1024, 820), (1024, 1024), (0, 1024)], fill=(92, 52, 34, 255))
for i in range(7):
    line([(0, 850 + i * 28), (1024, 838 + i * 30)], (70, 38, 26, 160), 3)

# garland swags with baubles across the top
for swag in range(3):
    cx = 170 + swag * 340
    pts = []
    for i in range(41):
        t = i / 40
        pts.append((cx - 180 + 360 * t, 18 + 74 * math.sin(math.pi * t)))
    line(pts, GREEN_D, 13)
    line([(x, y - 4) for x, y in pts], GREEN, 7)
    for i in range(1, 8):
        x, y = pts[i * 5]
        col = [(230, 60, 60), (250, 200, 70), (90, 170, 255), (255, 130, 190)][i % 4]
        ell(x - 11, y + 2, x + 11, y + 24, fill=col + (255,), outline=INK, width=int(2 * S))

# Christmas tree, left background (one bauble already knocked to the floor)
poly([(118, 118), (28, 330), (208, 330)], fill=GREEN_D)
poly([(118, 205), (8, 455), (228, 455)], fill=GREEN)
poly([(118, 300), (-12, 585), (248, 585)], fill=GREEN_D)
rrect(100, 575, 138, 640, 6, fill=(96, 58, 32, 255), outline=INK, width=int(3 * S))
for _ in range(46):
    tx = random.uniform(20, 216)
    ty = random.uniform(150, 560)
    if abs(tx - 118) < (ty - 100) * 0.34:
        col = random.choice([(235, 70, 70), (252, 205, 80), (120, 200, 255), (255, 240, 200)])
        ell(tx - 9, ty - 9, tx + 9, ty + 9, fill=col + (255,))
# star
star = []
for i in range(10):
    a = -math.pi / 2 + i * math.pi / 5
    r = 34 if i % 2 == 0 else 15
    star.append((118 + r * math.cos(a), 104 + r * math.sin(a)))
poly(star, fill=(255, 214, 84, 255), outline=INK, width=int(3 * S))
ell(268, 952, 300, 984, fill=(235, 70, 70, 255), outline=INK, width=int(3 * S))
ell(276, 958, 286, 968, fill=(255, 255, 255, 200))

# framed picture knocked crooked on the wall, right
img2 = Image.new("RGBA", (X(240), X(190)), (0, 0, 0, 0))
pd = ImageDraw.Draw(img2)
pd.rounded_rectangle([0, 0, X(240), X(190)], radius=X(8), fill=(120, 76, 40, 255), outline=INK, width=int(5 * S))
pd.rectangle([X(18), X(18), X(222), X(172)], fill=(196, 224, 238, 255))
pd.polygon([(X(18), X(172)), (X(90), X(70)), (X(150), X(172))], fill=(240, 248, 255, 255))
pd.polygon([(X(110), X(172)), (X(175), X(90)), (X(222), X(172))], fill=(225, 240, 250, 255))
pd.ellipse([X(178), X(32), X(212), X(66)], fill=(255, 220, 110, 255))
img2 = img2.rotate(9, expand=True, resample=Image.BICUBIC)
img.paste(img2, (int(X(772)), int(X(128))), img2)
d = ImageDraw.Draw(img, "RGBA")


# warm lamplight glow behind the culprit (blurred so it has no hard rings)
glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(box(685 - 400, 430 - 400, 685 + 400, 430 + 400), fill=(255, 196, 110, 72))
glow = glow.filter(ImageFilter.GaussianBlur(X(70)))
img.paste(glow, (0, 0), glow)
d = ImageDraw.Draw(img, "RGBA")

# ---- the dog (behind the table, centre-right, caught mid-freeze) ----
# tail sticking out sideways, wagging guiltily with motion arcs
poly([(800, 640), (930, 560), (958, 592), (845, 700)], fill=GOLD_D, outline=INK, width=int(4 * S))
for r in (52, 82):
    d.arc(box(905 - r, 545 - r, 905 + r, 545 + r), start=-58, end=38,
          fill=(255, 240, 200, 200), width=int(5 * S))

# body: sitting upright like a dinner guest who belongs there
ell(520, 470, 850, 860, fill=GOLD, outline=INK, width=int(5 * S))
ell(600, 570, 775, 850, fill=GOLD_L)
# red Christmas jumper with a snowflake, stretched over a very full belly
ell(532, 492, 838, 800, fill=RED, outline=INK, width=int(4 * S))
ell(618, 592, 758, 792, fill=GOLD_L)
line([(548, 688), (822, 688)], (255, 240, 210, 255), 8)
cx, cy = 572, 652
for a in range(0, 360, 60):
    line([(cx, cy), (cx + 26 * math.cos(math.radians(a)), cy + 26 * math.sin(math.radians(a)))],
         (255, 246, 225, 255), 7)
ell(cx - 9, cy - 9, cx + 9, cy + 9, fill=(255, 246, 225, 255))
# gravy splatter down the jumper: evidence
for gx, gy, gr in [(610, 655, 16), (745, 640, 12), (688, 672, 10), (640, 618, 8)]:
    ell(gx - gr, gy - gr * 0.7, gx + gr, gy + gr * 0.7, fill=(122, 72, 30, 230))

# left paw (viewer right) hidden behind his back, still clutching a drumstick
poly([(800, 560), (900, 640), (864, 692), (770, 622)], fill=GOLD_D, outline=INK, width=int(4 * S))
ell(828, 548, 936, 644, fill=(176, 96, 44, 255), outline=INK, width=int(4 * S))   # drumstick meat
ell(844, 562, 906, 604, fill=(205, 130, 66, 255))
line([(918, 626), (960, 668)], (255, 248, 230, 255), 15)                        # bone
ell(948, 652, 980, 684, fill=(255, 248, 230, 255), outline=INK, width=int(3 * S))
ell(934, 672, 966, 702, fill=(255, 248, 230, 255), outline=INK, width=int(3 * S))
ell(812, 596, 892, 678, fill=GOLD, outline=INK, width=int(4 * S))               # paw over it
for i in range(3):
    line([(834 + i * 20, 664), (838 + i * 20, 640)], INK, 4)

# right paw raised in a "whoa, wasn't me" stop gesture, stained cranberry-red
poly([(575, 615), (445, 545), (480, 482), (612, 548)], fill=GOLD, outline=INK, width=int(4 * S))
ell(362, 398, 492, 548, fill=GOLD_L, outline=INK, width=int(5 * S))             # paw pad facing us
ell(398, 458, 458, 518, fill=(214, 110, 96, 255))                               # main pad
for tx, ty in [(384, 432), (428, 416), (470, 432)]:
    ell(tx - 19, ty - 23, tx + 19, ty + 23, fill=(214, 110, 96, 255), outline=INK, width=int(3 * S))
for gx, gy, gr in [(392, 492, 16), (468, 488, 13), (428, 532, 12)]:              # cranberry stains
    ell(gx - gr, gy - gr * 0.75, gx + gr, gy + gr * 0.75, fill=CRAN[:3] + (215,))


# ears pinned flat back: the universal guilty semaphore
poly([(560, 300), (452, 430), (512, 500), (600, 400)], fill=GOLD_D, outline=INK, width=int(4 * S))
poly([(800, 290), (905, 405), (852, 492), (768, 395)], fill=GOLD_D, outline=INK, width=int(4 * S))
poly([(545, 330), (492, 425), (528, 462), (578, 395)], fill=(170, 96, 40, 255))
poly([(812, 322), (862, 408), (832, 452), (786, 390)], fill=(170, 96, 40, 255))

# head
ell(525, 215, 845, 545, fill=GOLD, outline=INK, width=int(5 * S))
ell(585, 235, 700, 330, fill=(244, 190, 105, 160))          # forehead sheen
# muzzle, thoroughly incriminated
ell(590, 395, 790, 545, fill=GOLD_L, outline=INK, width=int(4 * S))
for gx, gy, gr in [(625, 470, 26), (752, 462, 22), (690, 518, 20), (648, 512, 14)]:
    ell(gx - gr, gy - gr * 0.65, gx + gr, gy + gr * 0.65, fill=(122, 72, 30, 200))
for gx, gy, gr in [(660, 448, 13), (722, 500, 12), (618, 500, 10)]:
    ell(gx - gr, gy - gr * 0.7, gx + gr, gy + gr * 0.7, fill=CRAN[:3] + (220,))
# a sprig of parsley stuck to his chin
for a in (-50, -15, 25, 60):
    ex = 742 + 30 * math.cos(math.radians(a + 90))
    ey = 528 + 30 * math.sin(math.radians(a + 90))
    line([(742, 528), (ex, ey)], (34, 130, 62, 255), 6)
    ell(ex - 10, ey - 10, ex + 10, ey + 10, fill=(52, 160, 80, 255))

# nose with a cranberry stuck on it
ell(648, 398, 728, 462, fill=(52, 34, 34, 255), outline=INK, width=int(3 * S))
ell(664, 408, 694, 428, fill=(255, 255, 255, 190))
ell(706, 430, 738, 462, fill=CRAN, outline=INK, width=int(3 * S))
ell(714, 436, 726, 448, fill=(255, 200, 210, 255))

# mouth: tight, wobbly, over-innocent grin with one tooth showing
pts = [(632 + i * 4, 494 + 5 * math.sin(i * 1.15)) for i in range(29)]
line(pts, INK, 6)
poly([(672, 497), (692, 497), (682, 520)], fill=(255, 252, 244, 255), outline=INK, width=int(3 * S))
# a strand of tinsel hanging from the corner of his mouth
line([(752, 488), (778, 528), (766, 562)], (240, 190, 60, 255), 6)
ell(758, 556, 776, 574, fill=(240, 190, 60, 255))

# eyes: huge, white all round, pupils sliding sideways toward the exit
for ex in (612, 738):
    ell(ex - 52, 292, ex + 52, 402, fill=(255, 252, 246, 255), outline=INK, width=int(5 * S))
    ell(ex + 6, 322, ex + 44, 374, fill=(40, 26, 22, 255))          # pupil hard right
    ell(ex + 14, 330, ex + 28, 346, fill=(255, 255, 255, 255))
    ell(ex - 34, 352, ex - 22, 364, fill=(255, 255, 255, 170))
    # worried brow, raised in the middle
    line([(ex - 48, 282), (ex, 258), (ex + 48, 276)], INK, 9)
# sweat drops flying off
for sx, sy in [(500, 292), (868, 430), (892, 500)]:
    poly([(sx, sy - 26), (sx - 15, sy + 12), (sx + 15, sy + 12)], fill=(140, 210, 255, 255), outline=INK, width=int(3 * S))
    ell(sx - 15, sy - 2, sx + 15, sy + 26, fill=(140, 210, 255, 255), outline=INK, width=int(3 * S))

# crooked tinsel halo: he is an angel, obviously
d.ellipse(box(596, 168, 782, 226), outline=(255, 214, 84, 255), width=int(13 * S))
d.ellipse(box(596, 168, 782, 226), outline=(255, 246, 200, 255), width=int(5 * S))
# Santa hat sliding off the other side
poly([(545, 262), (470, 120), (612, 196)], fill=RED, outline=INK, width=int(4 * S))
ell(442, 96, 500, 154, fill=(255, 250, 240, 255), outline=INK, width=int(3 * S))
rrect(528, 238, 668, 282, 20, fill=(255, 250, 240, 255), outline=INK, width=int(3 * S))


# ---- the ruined Christmas dinner table (foreground) ----
poly([(60, 700), (964, 700), (1024, 1024), (0, 1024)], fill=(252, 246, 232, 255), outline=INK, width=int(5 * S))
poly([(430, 700), (600, 700), (660, 1024), (360, 1024)], fill=(178, 40, 52, 255))   # runner, dragged askew
for fx in range(90, 980, 74):                                                       # cloth folds
    line([(fx, 712), (fx - 26, 1010)], (226, 214, 192, 255), 6)
line([(60, 700), (964, 700)], INK, 5)

# cranberry paw-print trail marching across the cloth straight to the dog
def paw(cx, cy, s, ang, alpha=235):
    ca, sa = math.cos(ang), math.sin(ang)
    def rot(dx, dy):
        return (cx + (dx * ca - dy * sa) * s, cy + (dx * sa + dy * ca) * s)
    pts = [rot(26 * math.cos(a), 20 * math.sin(a)) for a in [i * math.pi / 12 for i in range(24)]]
    poly(pts, fill=CRAN[:3] + (alpha,))
    for dx, dy in [(-30, -26), (-11, -36), (11, -36), (30, -26)]:
        px, py = rot(dx, dy)
        ell(px - 10 * s, py - 13 * s, px + 10 * s, py + 13 * s, fill=CRAN[:3] + (alpha,))

paw(150, 930, 0.95, -0.5)
paw(262, 862, 0.9, -0.45)
paw(368, 800, 0.85, -0.4)
paw(472, 752, 0.8, -0.35)
paw(566, 722, 0.72, -0.3)

# the turkey: picked completely clean, ribs up, on a big platter
ell(120, 668, 520, 800, fill=(232, 236, 242, 255), outline=INK, width=int(4 * S))
ell(152, 682, 488, 786, fill=(206, 214, 226, 255))
ell(205, 612, 440, 748, fill=(244, 232, 205, 255), outline=INK, width=int(4 * S))  # carcass
for i in range(6):                                                                  # bare ribs
    rx = 238 + i * 34
    d.arc(box(rx - 36, 606, rx + 36, 750), start=195, end=345,
          fill=(168, 128, 84, 255), width=int(10 * S))
line([(222, 688), (424, 688)], (168, 128, 84, 255), 10)                            # spine
line([(322, 626), (322, 714)], (168, 128, 84, 255), 8)
line([(238, 664), (176, 620)], (255, 248, 230, 255), 14)
ell(150, 600, 182, 632, fill=(255, 248, 230, 255), outline=INK, width=int(3 * S))
ell(164, 614, 196, 646, fill=(255, 248, 230, 255), outline=INK, width=int(3 * S))
# one drumstick bone left, gnawed, plus the wishbone pulled already
line([(408, 660), (478, 612)], (255, 248, 230, 255), 14)
ell(466, 592, 498, 624, fill=(255, 248, 230, 255), outline=INK, width=int(3 * S))
ell(452, 606, 484, 638, fill=(255, 248, 230, 255), outline=INK, width=int(3 * S))
line([(300, 640), (272, 592)], (255, 248, 230, 255), 9)
line([(300, 640), (332, 594)], (255, 248, 230, 255), 9)
# stuffing and sprouts scattered everywhere
for _ in range(26):
    sx, sy = random.uniform(90, 940), random.uniform(716, 990)
    if 560 < sx < 820 and sy < 820:
        continue
    ell(sx - 13, sy - 11, sx + 13, sy + 11, fill=(86, 150, 70, 255), outline=(40, 90, 44, 255), width=int(2 * S))
    line([(sx - 8, sy), (sx + 8, sy)], (52, 110, 52, 255), 3)
for _ in range(18):
    sx, sy = random.uniform(90, 940), random.uniform(716, 990)
    ell(sx - 12, sy - 8, sx + 12, sy + 8, fill=(196, 140, 74, 255))


# overturned gravy boat, still pouring
ell(648, 772, 796, 866, fill=(240, 242, 248, 255), outline=INK, width=int(4 * S))
poly([(656, 792), (606, 826), (660, 846)], fill=(240, 242, 248, 255), outline=INK, width=int(4 * S))
ell(678, 786, 772, 826, fill=(122, 72, 30, 255))
d.arc(box(756, 762, 838, 852), start=290, end=115, fill=INK, width=int(9 * S))
ell(692, 850, 756, 876, fill=(214, 220, 232, 255), outline=INK, width=int(3 * S))
poly([(620, 828), (584, 912), (652, 934), (662, 846)], fill=(122, 72, 30, 235))
ell(548, 904, 726, 962, fill=(122, 72, 30, 220))
ell(590, 918, 640, 940, fill=(160, 104, 52, 220))

# Christmas pudding smashed flat, holly sprig flung aside
ell(792, 856, 972, 952, fill=(92, 52, 34, 255), outline=INK, width=int(4 * S))
ell(820, 838, 944, 916, fill=(116, 68, 42, 255))
poly([(830, 862), (880, 820), (900, 866), (940, 836), (934, 892), (852, 900)],
     fill=(255, 250, 240, 255))                                                      # icing splat
for bx, by in [(856, 888), (902, 876), (928, 906)]:
    ell(bx - 9, by - 9, bx + 9, by + 9, fill=RED, outline=INK, width=int(2 * S))
line([(962, 828), (996, 790)], (34, 130, 62, 255), 6)
ell(984, 772, 1012, 800, fill=(52, 160, 80, 255), outline=INK, width=int(2 * S))

# broken plate shards and a toppled candle (safely out, wax everywhere)
for sx, sy, a in [(120, 830, 0.4), (196, 892, 2.2), (880, 742, 1.1)]:
    d.pieslice(box(sx - 52, sy - 34, sx + 52, sy + 34), start=int(a * 57), end=int(a * 57) + 130,
               fill=(238, 242, 248, 255), outline=INK, width=int(3 * S))
    line([(sx - 18, sy), (sx + 20, sy + 6)], (170, 180, 196, 255), 4)
rrect(846, 676, 934, 706, 12, fill=(250, 240, 214, 255), outline=INK, width=int(3 * S))
ell(918, 672, 946, 710, fill=(238, 224, 188, 255), outline=INK, width=int(3 * S))
poly([(850, 706), (930, 706), (962, 742), (872, 748)], fill=(252, 246, 224, 200))
line([(852, 690), (838, 690)], INK, 5)
smoke = [(836 - 10 * math.sin(i * 0.9), 688 - i * 13) for i in range(6)]
line(smoke, (210, 214, 224, 220), 6)
# empty plates stacked in front of the dog: seconds, thirds, fourths
for i in range(4):
    ell(452, 886 - i * 17, 624, 950 - i * 17, fill=(240, 244, 250, 255), outline=INK, width=int(3 * S))
ell(488, 840, 588, 884, fill=(214, 222, 234, 255))
# a cracker pulled, paper crown on the table (he is wearing the other half's shame)
poly([(246, 978), (246, 930), (278, 958), (306, 922), (334, 958), (366, 930), (366, 978)],
     fill=(240, 190, 60, 255), outline=INK, width=int(3 * S))
line([(246, 964), (366, 964)], (196, 140, 30, 255), 5)

# speech bubble: the entire defence
rrect(548, 30, 992, 142, 42, fill=(255, 252, 246, 255), outline=INK, width=int(5 * S))
poly([(700, 138), (742, 138), (712, 198)], fill=(255, 252, 246, 255))
line([(700, 138), (712, 198)], INK, 5)
line([(742, 138), (712, 198)], INK, 5)
d.text((X(770), X(86)), "The cat did it.", font=font(52), fill=(52, 30, 26, 255), anchor="mm")

out = img.convert("RGB").resize((W, H), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("entry.png", out.size)

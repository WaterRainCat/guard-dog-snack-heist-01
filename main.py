#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist.

Pure-stdlib raster drawing (no PIL in the sandbox): a big dopey guard
dog in a cap proudly boosts a tiny raccoon onto the kitchen counter so
it can raid the cookie jar. Completely wordless. Writes one 1024x1024
PNG to $MAKEFUN_OUTPUT_DIR/entry.png, or /output/entry.png.
"""

import math
import os
import struct
import zlib

W = H = 1024

WALL = (252, 240, 214)
WALL_SHADE = (245, 226, 190)
FLOOR = (214, 176, 138)
FLOOR_LINE = (192, 152, 112)
INK = (62, 44, 30)
WINDOW = (168, 216, 240)
WINDOW_DARK = (120, 186, 224)
CURTAIN = (232, 120, 110)
COUNTER = (150, 104, 66)
COUNTER_TOP = (186, 138, 92)
CABINET = (64, 138, 140)
CABINET_DARK = (48, 112, 116)
DOG = (238, 178, 92)
DOG_DARK = (208, 142, 60)
DOG_LIGHT = (250, 208, 140)
CREAM = (255, 242, 214)
NOSE = (70, 46, 38)
PINK = (244, 150, 160)
TONGUE = (240, 120, 140)
NAVY = (44, 62, 110)
RED = (214, 70, 64)
GOLD = (250, 196, 64)
GRAY = (150, 152, 160)
GRAY_DARK = (96, 98, 110)
GRAY_LIGHT = (206, 208, 214)
MASK = (52, 52, 62)
WHITE = (255, 255, 255)
COOKIE = (196, 138, 80)
COOKIE_DARK = (140, 92, 48)
GLASS = (196, 230, 242)
GREEN = (110, 190, 110)
YELLOW = (252, 214, 84)
PURPLE = (150, 110, 200)

px = bytearray(W * H * 3)


def set_px(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            set_px(x, y, color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                set_px(x, y, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def polygon(points, color):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    for y in range(max(0, int(min(ys))), min(H, int(max(ys)) + 1)):
        for x in range(max(0, int(min(xs))), min(W, int(max(xs)) + 1)):
            inside = False
            j = len(points) - 1
            for i in range(len(points)):
                xi, yi = points[i]
                xj, yj = points[j]
                if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
                    inside = not inside
                j = i
            if inside:
                set_px(x, y, color)


def line(x0, y0, x1, y1, width, color):
    steps = max(2, int(math.hypot(x1 - x0, y1 - y0)))
    for s in range(steps + 1):
        t = s / steps
        circle(int(x0 + (x1 - x0) * t), int(y0 + (y1 - y0) * t), width // 2, color)


def arc(cx, cy, r, a0, a1, width, color):
    steps = 60
    for s in range(steps + 1):
        a = a0 + (a1 - a0) * s / steps
        circle(int(cx + r * math.cos(a)), int(cy + r * math.sin(a)), width // 2, color)


def star(cx, cy, r, color):
    pts = []
    for i in range(10):
        rad = r if i % 2 == 0 else r * 0.45
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    polygon(pts, color)


def heart(cx, cy, s, color):
    circle(cx - s // 2, cy, s // 2, color)
    circle(cx + s // 2, cy, s // 2, color)
    polygon([(cx - s, cy + s // 4), (cx + s, cy + s // 4), (cx, cy + s + s // 2)], color)


def cookie(cx, cy, r):
    circle(cx, cy, r, COOKIE)
    for dx, dy in [(-0.4, -0.3), (0.3, -0.45), (0.05, 0.1), (-0.35, 0.4), (0.45, 0.35)]:
        circle(int(cx + dx * r), int(cy + dy * r), max(3, r // 6), COOKIE_DARK)


def draw():
    # Room
    rect(0, 0, W, 830, WALL)
    rect(0, 830, W, H, FLOOR)
    for y in (880, 940, 1000):
        rect(0, y, W, y + 5, FLOOR_LINE)
    for x in range(0, W, 170):
        rect(x, 830, x + 4, H, FLOOR_LINE)
    # Wall tiles hint
    for x in range(520, W, 86):
        rect(x, 90, x + 3, 520, WALL_SHADE)
    for y in range(90, 520, 86):
        rect(520, y, W, y + 3, WALL_SHADE)

    # Window with night sky and moon (the heist happens at night)
    rect(56, 64, 356, 364, WHITE)
    rect(76, 84, 336, 344, (44, 58, 104))
    rect(196, 84, 216, 344, WHITE)
    rect(76, 204, 336, 224, WHITE)
    circle(272, 140, 34, YELLOW)
    circle(290, 128, 30, (44, 58, 104))
    for sx, sy in [(110, 120), (150, 170), (120, 270), (280, 280), (160, 310), (310, 200)]:
        star(sx, sy, 10, WHITE)
    polygon([(56, 64), (130, 64), (104, 364), (56, 364)], CURTAIN)
    polygon([(356, 64), (282, 64), (308, 364), (356, 364)], CURTAIN)

    # Counter and cabinets (right side)
    rect(548, 548, W, 856, CABINET)
    rect(528, 512, W, 556, COUNTER_TOP)
    rect(528, 544, W, 556, COUNTER)
    for x0 in (576, 740, 896):
        rect(x0, 584, x0 + 128, 820, CABINET_DARK)
        rect(x0 + 10, 594, x0 + 118, 810, CABINET)
        circle(x0 + 104, 700, 9, GOLD)
    # One cabinet door swung open, snack boxes spilling
    polygon([(576, 584), (470, 640), (470, 860), (576, 820)], CABINET_DARK)
    polygon([(566, 600), (486, 648), (486, 838), (566, 806)], CABINET)

    # Snacks on the counter: chip bag, cupcake, banana bunch
    polygon([(596, 512), (606, 408), (636, 428), (660, 404), (686, 428), (706, 408), (714, 512)], RED)
    ellipse(655, 466, 34, 30, YELLOW)
    circle(655, 466, 17, WHITE)
    polygon([(726, 512), (736, 466), (786, 466), (796, 512)], PURPLE)
    ellipse(761, 458, 34, 24, PINK)
    circle(761, 432, 11, RED)
    circle(986, 492, 20, RED)
    ellipse(992, 470, 12, 7, GREEN)

    # Cookie jar, lid off and tipped beside it
    rect(806, 386, 946, 512, GLASS)
    ellipse(876, 386, 70, 16, GLASS)
    cookie(848, 472, 34)
    cookie(904, 478, 32)
    cookie(876, 428, 30)
    ellipse(876, 512, 70, 12, WINDOW_DARK)
    ellipse(962, 462, 15, 46, RED)
    circle(962, 462, 10, GOLD)

    # Spilled snacks on the floor
    cookie(640, 920, 30)
    cookie(730, 962, 26)
    cookie(540, 968, 24)
    for cx, cy in [(600, 880), (690, 900), (790, 930), (500, 920), (820, 890)]:
        circle(cx, cy, 7, COOKIE_DARK)
    # Paw prints leading to the counter
    for cx, cy in [(180, 950), (300, 978), (430, 946)]:
        ellipse(cx, cy, 20, 15, FLOOR_LINE)
        for dx in (-22, -8, 8, 22):
            circle(cx + dx, cy - 24, 8, FLOOR_LINE)

    # --- The guard dog: big, golden, thrilled to help ---
    # Wagging tail with motion arcs
    line(210, 760, 96, 640, 46, DOG_DARK)
    circle(92, 632, 30, DOG_LIGHT)
    arc(150, 690, 96, 2.6, 3.9, 9, DOG_DARK)
    arc(150, 690, 132, 2.7, 3.8, 9, DOG_DARK)
    # Body and belly
    ellipse(372, 700, 196, 216, DOG)
    ellipse(388, 742, 128, 158, CREAM)
    # Hind feet
    ellipse(256, 918, 76, 34, DOG_DARK)
    ellipse(492, 918, 76, 34, DOG_DARK)
    for fx in (216, 256, 296, 452, 492, 532):
        line(fx, 900, fx, 930, 7, INK)
    # Left paw raised in a cheerful wave
    line(230, 620, 140, 500, 62, DOG)
    ellipse(132, 478, 44, 52, DOG_LIGHT)
    for dx in (-26, 0, 26):
        line(132 + dx, 446, 132 + dx, 478, 7, DOG_DARK)
    # Right front leg extended flat: the raccoon's stepping stone
    line(500, 636, 676, 540, 66, DOG)
    ellipse(694, 532, 56, 30, DOG_LIGHT)
    for dx in (-30, 0, 30):
        line(694 + dx, 516, 694 + dx, 540, 7, DOG_DARK)
    # Head
    ellipse(238, 392, 56, 118, DOG_DARK)   # left ear
    ellipse(520, 392, 56, 118, DOG_DARK)   # right ear
    circle(378, 400, 158, DOG)
    ellipse(378, 300, 120, 62, DOG_LIGHT)
    # Muzzle, nose, huge grin, tongue out
    ellipse(392, 478, 96, 66, CREAM)
    ellipse(398, 442, 34, 24, NOSE)
    circle(386, 434, 9, WHITE)
    arc(392, 470, 62, 0.25, math.pi - 0.25, 11, INK)
    ellipse(430, 532, 30, 44, TONGUE)
    line(430, 500, 430, 556, 6, RED)
    # Eyes: big, looking up-right at his partner in crime, brows raised
    for ex in (312, 444):
        circle(ex, 382, 30, WHITE)
        circle(ex + 11, 372, 15, INK)
        circle(ex + 16, 366, 5, WHITE)
    arc(312, 336, 36, math.pi * 1.15, math.pi * 1.85, 10, DOG_DARK)
    arc(444, 336, 36, math.pi * 1.15, math.pi * 1.85, 10, DOG_DARK)
    # Rosy cheeks
    ellipse(272, 468, 30, 18, PINK)
    ellipse(496, 468, 30, 18, PINK)
    # Guard cap, worn at a proud tilt, with a star badge (no lettering)
    ellipse(368, 262, 138, 66, NAVY)
    rect(230, 252, 506, 286, NAVY)
    ellipse(452, 286, 104, 22, NAVY)
    star(368, 246, 30, GOLD)
    # Collar with badge
    arc(378, 540, 118, 0.35, math.pi - 0.35, 30, RED)
    circle(378, 656, 30, GOLD)
    star(378, 656, 21, (214, 150, 40))

    # Hearts: he adores his little accomplice
    heart(150, 420, 22, PINK)
    heart(196, 356, 15, RED)
    heart(566, 300, 17, PINK)

    # --- The raccoon: tiny, masked, delighted ---
    # Ringed tail curling behind
    tail_pts = [(648, 492), (584, 528), (540, 500), (536, 442), (572, 408)]
    for i in range(len(tail_pts) - 1):
        line(tail_pts[i][0], tail_pts[i][1], tail_pts[i + 1][0], tail_pts[i + 1][1],
             44, GRAY if i % 2 == 0 else GRAY_DARK)
    # Body standing on the dog's paw
    ellipse(692, 448, 66, 78, GRAY)
    ellipse(700, 472, 42, 54, GRAY_LIGHT)
    ellipse(664, 524, 26, 13, GRAY_DARK)   # feet on the paw
    ellipse(724, 524, 26, 13, GRAY_DARK)
    # One arm reaching into the jar, the other hugging a cookie
    line(736, 420, 838, 392, 34, GRAY)
    cookie(852, 388, 26)
    line(648, 440, 612, 492, 34, GRAY)
    cookie(606, 508, 30)
    # Head with mask
    polygon([(646, 330), (630, 272), (682, 306)], GRAY_DARK)
    polygon([(746, 330), (764, 272), (712, 306)], GRAY_DARK)
    polygon([(650, 322), (642, 288), (672, 308)], PINK)
    polygon([(742, 322), (752, 288), (722, 308)], PINK)
    circle(696, 352, 70, GRAY)
    ellipse(696, 352, 66, 30, MASK)
    ellipse(700, 398, 40, 28, GRAY_LIGHT)
    ellipse(704, 386, 14, 10, NOSE)
    arc(700, 398, 24, 0.3, math.pi - 0.3, 8, INK)
    # Gleeful eyes inside the mask, glancing at the jar
    for ex in (668, 724):
        circle(ex, 350, 15, WHITE)
        circle(ex + 6, 348, 8, INK)
        circle(ex + 9, 344, 3, WHITE)
    ellipse(640, 392, 16, 10, PINK)
    ellipse(756, 392, 16, 10, PINK)

    # Sparkles around the loot
    for sx, sy, sr in [(790, 330, 16), (958, 356, 14), (612, 372, 13), (880, 300, 15)]:
        star(sx, sy, sr, GOLD)


def main() -> None:
    draw()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.png")

    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(kind, data):
        c = struct.pack(">I", len(data)) + kind + data
        return c + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    tmp = target + ".tmp"
    with open(tmp, "wb") as f:
        f.write(png)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)


if __name__ == "__main__":
    main()

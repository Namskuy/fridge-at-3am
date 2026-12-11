#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

Draws ONE 1024x1024 PNG of a fridge's secret night life, procedurally,
with a hand-written rasterizer + PNG encoder (stdlib only, no network,
no randomness, fully deterministic).

Scene (one frame, one joke, readable in two seconds at thumbnail size):
under the fridge bulb's warm glow, a birthday cake with a slice already
eaten has left its plate behind and is escaping down a spaghetti rope
from the top shelf, gripping it with both arms, while the milk carton
below watches in shock, arms raised. The cake is not pretending it was
never touched -- it is fleeing before the humans finish it. The rope is
spaghetti: a fridge-native escape tool.

Bismillah.
"""

import math
import os
import struct
import sys
import zlib

W = 1024
H = 1024
OUT_NAME = "entry.png"


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h):
        self.w = w
        self.h = h
        self.px = bytearray(w * h * 3)

    def _idx(self, x, y):
        return (y * self.w + x) * 3

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = self._idx(x, y)
            self.px[i] = c[0]
            self.px[i + 1] = c[1]
            self.px[i + 2] = c[2]

    def blend(self, x, y, c, a):
        """Blend colour c over pixel (x, y) with alpha a in [0, 1]."""
        if 0 <= x < self.w and 0 <= y < self.h and a > 0.0:
            i = self._idx(x, y)
            if a >= 1.0:
                self.px[i] = c[0]
                self.px[i + 1] = c[1]
                self.px[i + 2] = c[2]
            else:
                b = 1.0 - a
                self.px[i] = int(c[0] * a + self.px[i] * b)
                self.px[i + 1] = int(c[1] * a + self.px[i + 1] * b)
                self.px[i + 2] = int(c[2] * a + self.px[i + 2] * b)

    def fill_rect(self, x0, y0, x1, y1, c):
        x0 = max(0, int(x0))
        y0 = max(0, int(y0))
        x1 = min(self.w, int(x1))
        y1 = min(self.h, int(y1))
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(c) * (x1 - x0)
        for y in range(y0, y1):
            i = self._idx(x0, y)
            self.px[i:i + len(row)] = row

    def vgrad(self, x0, y0, x1, y1, c0, c1):
        """Vertical gradient rectangle."""
        x0 = max(0, int(x0))
        y0 = max(0, int(y0))
        x1 = min(self.w, int(x1))
        y1 = min(self.h, int(y1))
        span = max(1, y1 - y0)
        for y in range(y0, y1):
            t = (y - y0) / span
            c = (int(c0[0] + (c1[0] - c0[0]) * t),
                 int(c0[1] + (c1[1] - c0[1]) * t),
                 int(c0[2] + (c1[2] - c0[2]) * t))
            row = bytes(c) * (x1 - x0)
            i = self._idx(x0, y)
            self.px[i:i + len(row)] = row

    def hline(self, x0, x1, y, c):
        self.fill_rect(x0, y, x1, y + 1, c)

    def circle(self, cx, cy, r, c):
        r = int(r)
        cx = int(cx)
        cy = int(cy)
        for dy in range(-r, r + 1):
            dx = int(math.sqrt(max(0, r * r - dy * dy)))
            self.hline(cx - dx, cx + dx + 1, cy + dy, c)

    def ellipse(self, cx, cy, rx, ry, c):
        rx = int(rx)
        ry = int(ry)
        cx = int(cx)
        cy = int(cy)
        for dy in range(-ry, ry + 1):
            t = 1.0 - (dy * dy) / float(ry * ry)
            dx = int(rx * math.sqrt(max(0.0, t)))
            self.hline(cx - dx, cx + dx + 1, cy + dy, c)

    def rrect(self, x0, y0, x1, y1, r, c):
        x0 = int(x0)
        y0 = int(y0)
        x1 = int(x1)
        y1 = int(y1)
        r = int(min(r, (x1 - x0) // 2, (y1 - y0) // 2))
        self.fill_rect(x0 + r, y0, x1 - r, y1, c)
        self.fill_rect(x0, y0 + r, x1, y1 - r, c)
        for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r),
                       (x0 + r, y1 - r), (x1 - r, y1 - r)):
            self.circle(cx, cy, r, c)

    def poly(self, pts, c):
        """Scanline fill of a polygon given as [(x, y), ...]."""
        if len(pts) < 3:
            return
        ys = [p[1] for p in pts]
        y0 = max(0, int(math.ceil(min(ys))))
        y1 = min(self.h - 1, int(math.floor(max(ys))))
        n = len(pts)
        for y in range(y0, y1 + 1):
            xs = []
            for i in range(n):
                x1, y1p = pts[i]
                x2, y2p = pts[(i + 1) % n]
                if (y1p <= y < y2p) or (y2p <= y < y1p):
                    t = (y - y1p) / float(y2p - y1p)
                    xs.append(x1 + t * (x2 - x1))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                self.hline(int(math.ceil(xs[k])), int(math.floor(xs[k + 1])) + 1, y, c)

    def thick_line(self, x0, y0, x1, y1, w, c):
        """A thick line drawn as overlapping circles (round caps)."""
        dx = x1 - x0
        dy = y1 - y0
        dist = math.hypot(dx, dy)
        steps = max(1, int(dist))
        r = max(1, int(w // 2))
        for s in range(steps + 1):
            t = s / float(steps)
            self.circle(x0 + dx * t, y0 + dy * t, r, c)

    def wavy_line(self, x, y0, y1, amp, period, w, c):
        """Vertical wavy line (spaghetti strand)."""
        y = int(y0)
        prev = None
        while y <= int(y1):
            xx = x + amp * math.sin((y - y0) * 2.0 * math.pi / period)
            if prev is not None:
                self.thick_line(prev[0], prev[1], xx, y, w, c)
            prev = (xx, y)
            y += 2

    def arc(self, cx, cy, r, a0, a1, w, c):
        """Thick arc (angles in radians), drawn as small segments."""
        steps = max(4, int(abs(a1 - a0) * r / 2))
        prev = None
        for s in range(steps + 1):
            a = a0 + (a1 - a0) * s / float(steps)
            p = (cx + r * math.cos(a), cy + r * math.sin(a))
            if prev is not None:
                self.thick_line(prev[0], prev[1], p[0], p[1], w, c)
            prev = p

    def glow(self, cx, cy, radius, c, peak):
        """Additive radial glow: colour c added, strength peak at centre."""
        r = int(radius)
        x0 = max(0, cx - r)
        x1 = min(self.w, cx + r + 1)
        y0 = max(0, cy - r)
        y1 = min(self.h, cy + r + 1)
        for y in range(y0, y1):
            dy = y - cy
            for x in range(x0, x1):
                dx = x - cx
                d = math.sqrt(dx * dx + dy * dy)
                if d >= r:
                    continue
                t = 1.0 - d / r
                a = peak * t * t
                i = self._idx(x, y)
                self.px[i] = min(255, int(self.px[i] + c[0] * a))
                self.px[i + 1] = min(255, int(self.px[i + 1] + c[1] * a))
                self.px[i + 2] = min(255, int(self.px[i + 2] + c[2] * a))


# ------------------------------------------------------------- seven-seg
SEG = {
    "0": "abcdef",
    "1": "bc",
    "2": "abged",
    "3": "abgcd",
    "4": "fgbc",
    "5": "afgcd",
    "6": "afgedc",
    "7": "abc",
    "8": "abcdefg",
    "9": "abcdfg",
}


def seven_seg(cv, x, y, digit, s, t, c):
    """Draw one seven-segment digit; s = segment length, t = thickness."""
    # segments: a top, b top-right, c bottom-right, d bottom,
    #           e bottom-left, f top-left, g middle
    on = SEG[digit]
    if "a" in on:
        cv.fill_rect(x + t, y, x + s - t, y + t, c)
    if "g" in on:
        cv.fill_rect(x + t, y + s, x + s - t, y + s + t, c)
    if "d" in on:
        cv.fill_rect(x + t, y + 2 * s, x + s - t, y + 2 * s + t, c)
    if "f" in on:
        cv.fill_rect(x, y + t, x + t, y + s, c)
    if "b" in on:
        cv.fill_rect(x + s - t, y + t, x + s, y + s, c)
    if "e" in on:
        cv.fill_rect(x, y + s + t, x + t, y + 2 * s, c)
    if "c" in on:
        cv.fill_rect(x + s - t, y + s + t, x + s, y + 2 * s, c)


def draw_clock(cv, x, y, c):
    """Tiny incidental fridge clock reading 3:00 (the hour, not the joke)."""
    cv.rrect(x - 10, y - 10, x + 118, y + 52, 8, (38, 48, 70))
    s, t = 20, 5
    seven_seg(cv, x, y, "3", s, t, c)
    cv.fill_rect(x + s + 6, y + s - 2, x + s + 10, y + s + 2, c)
    cv.fill_rect(x + s + 6, y + 2 * s - 6, x + s + 10, y + 2 * s - 2, c)
    seven_seg(cv, x + s + 18, y, "0", s, t, c)
    seven_seg(cv, x + 2 * s + 26, y, "0", s, t, c)


# ---------------------------------------------------------------- scene
def draw_rope(cv, x, y0, y1, w=22):
    """Thick pale spaghetti rope with a twist texture, slight S-wave.

    Drawn in three passes: a darker gold edge, a pale-cream core, then
    short diagonal darker dashes across it so the twist reads even at
    thumbnail size. At 1024 px the rope is ~26 px wide (~6.5 px at
    256 px thumbnail) -- the clearest line in the image, by design:
    the whole joke hangs on it.
    """
    pts = []
    y = int(y0)
    while y <= int(y1):
        xx = x + 6 * math.sin((y - y0) * 2.0 * math.pi / 120)
        pts.append((xx, y))
        y += 4
    for i in range(len(pts) - 1):
        cv.thick_line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1],
                      w + 4, (172, 138, 58))
    for i in range(len(pts) - 1):
        cv.thick_line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1],
                      w, (252, 234, 168))
    # twist marks: diagonal darker dashes, alternating direction
    y = int(y0) + 14
    flip = 1
    while y < int(y1):
        xx = x + 6 * math.sin((y - y0) * 2.0 * math.pi / 120)
        cv.thick_line(xx - 9, y - 7 * flip, xx + 9, y + 7 * flip,
                      5, (216, 178, 88))
        flip = -flip
        y += 26


def draw_scene(cv):
    # --- fridge interior: dark night blue, lighter towards the bulb
    cv.vgrad(0, 0, W, H, (13, 20, 44), (4, 6, 15))
    # back wall panel
    cv.vgrad(70, 55, 954, 970, (20, 29, 58), (9, 13, 30))
    cv.fill_rect(70, 55, 954, 58, (46, 58, 92))
    # side walls catch a little light
    cv.vgrad(0, 0, 70, H, (16, 24, 50), (5, 8, 18))
    cv.vgrad(954, 0, W, H, (16, 24, 50), (5, 8, 18))

    # --- tiny clock: 3:00, upper left, dim green
    draw_clock(cv, 118, 108, (96, 205, 128))

    # --- shelves (top shelf y=380, middle shelf y=720)
    for sy in (380, 720):
        cv.fill_rect(70, sy, 954, sy + 16, (58, 70, 100))
        cv.fill_rect(70, sy, 954, sy + 4, (104, 118, 156))
        cv.fill_rect(70, sy + 16, 954, sy + 24, (8, 11, 24))

    # --- bulb + warm glow (the 3 a.m. light)
    cv.glow(512, 108, 470, (255, 214, 130), 0.55)
    cv.glow(512, 108, 170, (255, 226, 160), 0.45)
    cv.circle(512, 108, 26, (255, 244, 214))
    cv.circle(512, 108, 16, (255, 252, 235))
    cv.fill_rect(492, 76, 532, 86, (120, 118, 132))

    # --- THE ESCAPE: the top shelf holds only the cake's empty plate
    # --- (crumbs + one fallen candle) -- the cake itself is mid-descent
    # --- on the spaghetti rope, gripping it with both arms.
    # empty plate where the cake sat
    cv.ellipse(420, 372, 132, 22, (196, 202, 214))
    cv.ellipse(420, 368, 132, 20, (226, 231, 240))
    for cx, cy, r in ((368, 362, 5), (392, 356, 4), (452, 360, 5),
                      (478, 366, 4), (420, 352, 4)):
        cv.circle(cx, cy, r, (232, 122, 164))
    # one candle knocked over on the plate
    cv.thick_line(430, 356, 470, 348, 9, (255, 255, 255))
    cv.thick_line(430, 356, 470, 348, 3, (232, 122, 164))
    # a second candle still standing, abandoned
    cv.fill_rect(330, 316, 342, 366, (255, 255, 255))
    cv.fill_rect(330, 336, 342, 346, (232, 122, 164))
    cv.thick_line(336, 316, 339, 306, 3, (60, 40, 30))

    # --- spaghetti rope: one thick pale rope, anchored visibly on the
    # --- top shelf (a coil of it lies beside the empty plate) and
    # --- running CONTINUOUSLY down past the cake to the middle shelf.
    # --- It is the clearest line in the image: ~26 px wide, pale
    # --- cream against the dark fridge, twist texture, so it reads
    # --- at thumbnail size where the old 6 px strands vanished.
    # coil of rope on the top shelf, beside the empty plate: a short
    # tail lying on the shelf (clear of the plate, which ends at x=552)
    # and a loop over the shelf's front edge that the rope hangs from
    cv.thick_line(568, 370, 644, 366, 13, (252, 234, 168))
    cv.thick_line(600, 362, 616, 374, 5, (216, 178, 88))
    cv.arc(560, 384, 17, math.pi, 2.0 * math.pi, 18, (172, 138, 58))
    cv.arc(560, 384, 17, math.pi, 2.0 * math.pi, 12, (252, 234, 168))
    # the rope itself, shelf edge down past the cake
    draw_rope(cv, 560, 380, 720)

    # --- THE CAKE (centre, in the spotlight): pink, a slice already
    # --- eaten, dangling from the rope mid-descent, gripping it tight.
    # body
    cv.rrect(456, 478, 664, 648, 26, (232, 122, 164))
    # frosting dome + drips
    cv.ellipse(560, 494, 104, 46, (247, 158, 186))
    cv.ellipse(560, 478, 104, 32, (252, 178, 200))
    for dx in (-88, -58, -28, 2, 34, 66, 92):
        cv.circle(560 + dx, 532, 10, (247, 158, 186))
    # missing wedge (front-right): the eaten slice, layers showing
    cv.poly([(600, 536), (660, 560), (660, 648), (600, 648)], (250, 238, 214))
    cv.poly([(600, 562), (660, 578), (660, 590), (600, 578)], (122, 72, 52))
    cv.poly([(600, 606), (660, 618), (660, 630), (600, 620)], (122, 72, 52))
    # arms raised overhead, wrapping around the rope (drawn over the
    # body so the grip reads at thumbnail size); the rope then passes
    # IN FRONT of the arms at the grip, and the hands sit on top of
    # it, one slightly above the other -- wrapped around, not floating
    cv.thick_line(496, 500, 548, 436, 16, (232, 122, 164))
    cv.thick_line(624, 500, 574, 436, 16, (232, 122, 164))
    draw_rope(cv, 560, 398, 452)
    cv.circle(550, 430, 12, (232, 122, 164))
    cv.circle(572, 448, 12, (232, 122, 164))
    # cherry on top
    cv.circle(560, 462, 12, (214, 38, 64))
    cv.circle(556, 458, 4, (255, 120, 140))
    # cake face: determined eyes looking DOWN the rope, grim mouth,
    # angled brows -- this cake is escaping on purpose
    for ex, ey in ((516, 566), (584, 562)):
        cv.circle(ex, ey, 15, (255, 255, 255))
        cv.circle(ex + 2, ey + 5, 7, (30, 20, 30))
    cv.thick_line(502, 540, 528, 548, 5, (60, 25, 40))
    cv.thick_line(598, 540, 572, 548, 5, (60, 25, 40))
    cv.thick_line(540, 604, 580, 604, 5, (60, 25, 40))
    # dangling legs, kicking at the dark below
    cv.thick_line(516, 648, 506, 682, 13, (232, 122, 164))
    cv.thick_line(604, 648, 614, 682, 13, (232, 122, 164))

    # --- THE MILK (bottom left, on the middle shelf): shocked witness
    # arms thrown up towards the cake
    cv.thick_line(258, 648, 224, 566, 12, (238, 242, 250))
    cv.thick_line(352, 648, 388, 570, 12, (238, 242, 250))
    # carton body
    cv.rrect(248, 596, 362, 720, 10, (238, 242, 250))
    cv.poly([(248, 596), (362, 596), (344, 566), (266, 566)], (226, 232, 242))
    cv.fill_rect(292, 552, 318, 568, (66, 130, 200))
    cv.fill_rect(248, 660, 362, 720, (214, 222, 234))
    cv.fill_rect(248, 668, 362, 676, (66, 130, 200))
    # milk face: wide eyes staring up at the cake, open gasp mouth
    for ex, ey in ((282, 626), (328, 626)):
        cv.circle(ex, ey, 17, (255, 255, 255))
        cv.circle(ex + 3, ey - 6, 8, (28, 28, 34))
    cv.ellipse(305, 668, 11, 14, (52, 30, 38))

    # --- EGG CARTON (bottom right): one egg peeking, one egg watching
    cv.rrect(636, 676, 812, 720, 8, (150, 158, 178))
    for ex in (676, 724, 772):
        cv.ellipse(ex, 664, 24, 28, (246, 238, 220))
    cv.ellipse(724, 664, 24, 28, (252, 246, 232))
    # middle egg's eyes, peeking over the carton rim
    for ex in (716, 732):
        cv.circle(ex, 656, 6, (30, 26, 30))
    cv.arc(724, 668, 6, 0.2 * math.pi, 0.8 * math.pi, 3, (60, 40, 30))
    # left egg leaning out, watching the rope
    cv.ellipse(676, 660, 24, 28, (246, 238, 220))
    cv.circle(670, 652, 5, (30, 26, 30))
    cv.circle(684, 652, 5, (30, 26, 30))

    # --- PICKLE JAR (middle shelf, far right): green, silent witness
    cv.rrect(856, 600, 936, 720, 12, (44, 96, 64))
    cv.rrect(862, 606, 930, 714, 8, (58, 122, 80))
    for px, py in ((884, 640), (908, 664), (890, 692)):
        cv.ellipse(px, py, 14, 20, (96, 160, 84))
        cv.ellipse(px, py, 8, 13, (126, 190, 110))
    cv.fill_rect(856, 600, 936, 622, (150, 152, 158))
    cv.fill_rect(856, 622, 936, 628, (110, 112, 118))

    # --- fridge floor: dark silhouettes for depth
    cv.rrect(150, 880, 230, 960, 10, (32, 44, 74))
    cv.circle(190, 872, 14, (32, 44, 74))
    cv.rrect(780, 860, 860, 960, 10, (34, 46, 76))
    cv.fill_rect(806, 836, 834, 862, (34, 46, 76))
    cv.ellipse(512, 930, 90, 30, (28, 38, 66))
    cv.fill_rect(470, 900, 554, 934, (28, 38, 66))
    # faint rim light on the floor items from the bulb above
    cv.fill_rect(150, 880, 230, 886, (70, 84, 120))
    cv.fill_rect(780, 860, 860, 866, (70, 84, 120))

    # --- extra warm pool of light on the cake, the focal point
    cv.glow(560, 560, 250, (255, 214, 130), 0.16)


# ---------------------------------------------------------------- png
def encode_png(cv):
    raw = bytearray()
    stride = W * 3
    for y in range(H):
        raw.append(0)  # filter: None
        start = y * stride
        raw += cv.px[start:start + stride]
    comp = zlib.compress(bytes(raw), 6)

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        out += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", comp)
            + chunk(b"IEND", b""))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    cv = Canvas(W, H)
    draw_scene(cv)
    data = encode_png(cv)
    path = os.path.join(out_dir, OUT_NAME)
    with open(path, "wb") as f:
        f.write(data)
    sys.stdout.write("wrote %s %d bytes %dx%d\n" % (path, len(data), W, H))


if __name__ == "__main__":
    main()

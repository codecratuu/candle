"""Five candles, one small light at a time. by codecratu"""
# © 2026 codecratu. Free to run and learn from. Please do not repost.
import os
import sys
import time
import numpy as np

COLS, ROWS, FPS, SECONDS = 180, 98, 30, 15
SOLID = 0.16            # how much colour sits behind the letters
RAMP = np.array(list(" .:-~+=<>itcoxnevaurjzfYXUO08&%B$#@"))
rng = np.random.default_rng(12)
X, Y = np.meshgrid(np.arange(COLS) * 6.0, np.arange(ROWS) * 10.0)
DICE = rng.random((ROWS, COLS))
CHECK = np.indices((ROWS, COLS)).sum(0) % 2
MID, TABLE = 540, 896

# x, top of the wax, bottom of the wax, half width, lit at, blown at
CANDLES = [(540, 262, 474, 42, 1.3, 13.2),
           (728, 356, 556, 34, 3.5, 12.9),
           (352, 356, 556, 34, 4.6, 13.4),
           (912, 452, 632, 30, 5.8, 12.6),
           (168, 452, 632, 30, 6.9, 13.6)]

GOLD, WAX = (255, 184, 70), (246, 220, 176)
RED, LEAF, GLASS = (255, 40, 52), (70, 190, 84), (200, 228, 255)

# 1. the still life: paint, and which way every spot is facing
PAINT = np.zeros((ROWS, COLS, 3))
NX, NY = np.zeros(X.shape), np.zeros(X.shape)
SHINE = np.zeros(X.shape)


def put(where, colour, nx=0.0, ny=0.0, shine=0.0):
    PAINT[where] = colour
    for field, v in ((NX, nx), (NY, ny), (SHINE, shine)):
        field[where] = np.broadcast_to(v, X.shape)[where]


def turned(x, rows, wide, colour=GOLD, shine=0.7):
    # anything round, as if made on a lathe
    side = (X - x) / np.maximum(wide, 1)
    put(rows & (np.abs(side) < 1), colour, side, -0.25, shine)


def pipe(points, thick):
    # a bent brass tube along a curve
    p, near = np.array(points, float), np.full(X.shape, 1e9)
    for s in np.linspace(0, 1, 160):
        a = p
        while len(a) > 1:
            a = a[:-1] + (a[1:] - a[:-1]) * s
        dx, dy = X - a[0, 0], Y - a[0, 1]
        d = np.hypot(dx, dy * 0.8)
        hit = (d < thick) & (d < near)
        near[hit] = d[hit]
        put(hit, GOLD, dx / thick, dy / thick, 0.8)


def scroll(x, y, size, turn):
    # a little brass snail
    for s in np.linspace(0, 1, 90):
        a, r = turn * s * 8.2, size * (1 - 0.8 * s)
        dx = X - x - r * np.cos(a)
        dy = Y - y - r * np.sin(a)
        put(np.hypot(dx, dy * 0.8) < 7, GOLD, dx / 8, dy / 8, 0.8)


for way in (-1, 1):
    pipe([(MID, 800), (MID + way * 170, 890),
          (MID + way * 372, 850), (MID + way * 372, 664)], 11)
    pipe([(MID, 716), (MID + way * 90, 790),
          (MID + way * 188, 740), (MID + way * 188, 590)], 10)
    scroll(MID + way * 92, 672, 34, way)
    scroll(MID + way * 262, 776, 30, -way)

# the stem is fat and thin and fat again
BUMP = 19 + 13 * np.abs(np.sin((Y - 484) / 44)) ** 3
BUMP += 20 * np.exp(-((Y - 716) / 34) ** 2)
turned(MID, (Y > 480) & (Y < 850), BUMP)
for y, wide in ((846, 74), (862, 126), (880, 176)):
    turned(MID, np.abs(Y - y) < 10, X * 0 + wide)

# a red ribbon climbs around it
WIND = np.sin((Y - 500) / 24)
FRONT = np.cos((Y - 500) / 24) > -0.25
RIBBON = np.abs(X - MID - (BUMP + 6) * WIND) < 13
RIBBON &= FRONT & (np.abs(Y - 580) < 80)
put(RIBBON, RED, WIND, -0.2, 0.4)

# holly in the middle, three berries on top
for a in (1.2, 1.94, 0.45, 2.69, -0.35, 3.49):
    u = (X - MID) * np.cos(a) + (Y - 716) * np.sin(a)
    v = (Y - 716) * np.cos(a) - (X - MID) * np.sin(a)
    edge = 30 * np.sin(np.clip(u / 128, 0, 1) * np.pi)
    edge = edge * (0.62 + 0.38 * np.abs(np.cos(u / 11)))
    put(np.abs(v) < edge + 5 * (edge > 1), (10, 30, 16))
    put((np.abs(v) < edge) & (np.abs(v) > 3), LEAF, v / 25, -0.5, 0.6)
for x, y in ((-17, 724), (17, 724), (0, 698)):
    dx, dy = X - MID - x, Y - y
    put(np.hypot(dx, dy) < 20, (40, 6, 10))
    put(np.hypot(dx, dy) < 16, RED, dx / 16, dy / 16, 1.4)

for x, top, low, w, _, _ in CANDLES:
    # the dish, the cup, then the wax with its frozen drips
    turned(x, np.abs(Y - low - 7) < 8, X * 0 + w * 1.95)
    cup = np.sqrt(np.clip(1 - (Y - low - 14) / 42, 0, 1))
    turned(x, (Y > low + 14) & (Y < low + 56), w * 1.25 * cup)
    drip = 30 + 80 * np.abs(np.sin((X - x) / 7.3 + x))
    lip = np.where(Y < top + drip, 7, 0) + 2 * np.sin(Y / 23 + x)
    dent = 9 * (1 - ((X - x) / w) ** 2)
    turned(x, (Y > top + dent) & (Y < low), w + lip, WAX, 0.15)

# glass drops hang from the arms
DROPS = [(x, y) for way in (-1, 1) for x, y in (
    (MID + way * 92, 748), (MID + way * 150, 796),
    (MID + way * 230, 836), (MID + way * 318, 826))]
for x, y in DROPS:
    put((np.abs(X - x) < 4) & (Y > y) & (Y < y + 16), GOLD)
    u = np.clip((Y - y - 14) / 40, 0, 1)
    wide = 13 * np.sin(u ** 0.7 * np.pi)
    put(np.abs(X - x) < wide, GLASS, (X - x) / 13, 0, 1.8)


# 2. what each flame alone would light up, worked out only once
def lit_by(x, top, low, w):
    fx, fy = x - X, top - 44 - Y
    far = np.hypot(fx, fy) + 1
    face = (NX * fx + NY * fy) / far
    face = 0.22 + 0.78 * np.clip(face + 0.15, 0, 1)
    glint = np.clip(1 - np.abs(NX - 0.5 * fx / far) * 2.6, 0, 1) ** 2
    lamp = 1.5 / (1 + (far / 165) ** 2)
    lamp += 0.42 / (1 + (far / 460) ** 2)
    out = lamp * (face + SHINE * glint * 1.5)
    # wax glows from the inside, close to its own flame
    own = (np.abs(X - x) < w + 10) & (Y > top) & (Y < low)
    out += own * 0.8 * np.exp(-(Y - top) / 60)
    return out


SPOT = np.array([lit_by(*c[:4]) for c in CANDLES])
OLD = 0.82 + 0.36 * DICE        # a bit of age on everything
DUST = rng.random((70, 4))


def smooth(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def flame(k, t):
    # height, lean and brightness of one flame
    *_, on, off = CANDLES[k]
    if not on < t < off + 0.35:
        return 0.0, 0.0, 0.0
    s = t - on
    grow = 1 - np.exp(-s * 5) * np.cos(s * 13)
    shake = np.sin(t * 9 + k * 2) + np.sin(t * 14.3 + k * 5)
    blow = smooth((t - off + 0.35) / 0.7)
    high = grow * (1 + 0.035 * shake) * (1 - blow ** 2)
    lean = 7 * np.sin(t * 2.6 + k * 1.7) + 2 * shake - 95 * blow
    return high, lean, grow * (1 + 0.025 * shake) * (1 - blow)


def draw(t):
    fires = [flame(k, t) for k in range(5)]
    power = np.array([f[2] for f in fires])

    # 3. the light grows as every candle joins in
    light = np.tensordot(power, SPOT, 1) * OLD
    ink = PAINT * (light / (1 + 0.72 * light))[..., None]
    warm = np.clip(light - 0.9, 0, 1)[..., None]
    ink += warm * (PAINT > 0).any(2)[..., None] * (30, 24, 12)

    # 4. the polished table gives a little of it back
    back = np.clip(((2 * TABLE - Y) // 10).astype(int), 0, ROWS - 1)
    slip = np.round(1.2 * np.sin(Y / 6 + t * 1.5)).astype(int)
    side = np.clip(np.arange(COLS) + slip, 0, COLS - 1)
    under = Y > TABLE
    fade = 0.42 * np.exp(-(Y - TABLE) / 60)[..., None]
    pool = np.exp(-((X - MID) / 300) ** 2)[..., None]
    pool = pool * power.sum() * np.array((13, 7, 2.5))
    glass = ink[back, side] * fade + pool
    ink = np.where(under[..., None], glass, ink)

    for k, (x, top, _, w, on, off) in enumerate(CANDLES):
        high, lean, glow = fires[k]
        size = w / 42
        up = top + 2 - Y
        wick = (np.abs(X - x) < 5) & (up > -10) & (up < 14)
        if glow > 0:
            # 5. a round halo made of plus signs and dots
            far = np.hypot(X - x - lean * 0.3, Y - top + 66 * size)
            halo = np.exp(-(far / (100 * size + 18)) ** 2) * glow
            halo = halo * (CHECK * 0.75 + 0.25) * (0.7 + 0.6 * DICE)
            dark = PAINT[..., :1] < 1
            ink += halo[..., None] * (165, 84, 18) * dark

            # 6. the flame: blue foot, white heart, orange skin
            tall = max(150 * size * high, 1)
            u = (up - 8) / tall
            v = np.clip(u, 0, 1)
            body = v ** 0.42 * (1 - v) ** 0.8
            body = 46 * size * body * min(high * 1.4, 1)
            d = np.abs(X - x - lean * np.clip(u, 0, 1.2) ** 1.6)
            inside = (d < body + 1.5) & (u > 0) & (u < 1)
            hot = np.clip(1.25 - d / (body + 2) - 0.45 * u, 0, 1)
            fire = np.dstack([X * 0 + 255, 130 + 122 * hot,
                              24 + 190 * hot ** 2])
            foot = np.clip(1 - u / 0.17, 0, 1)[..., None]
            fire = fire * (1 - foot) + foot * np.array((70, 120, 255))
            ink[inside] = fire[inside]
            ink[wick & (u < 0.05)] = (120, 60, 30)
        elif t > off:
            # 7. blown out: a red wick and a ribbon of smoke
            s = t - off - 0.3
            ink[wick] = np.array((255, 70, 20)) * np.exp(-s * 2.5)
            curl = 16 * np.sin(up / 34 - t * 5)
            path = x + curl * np.clip(up / 90, 0, 1)
            puff = np.exp(-((X - path) / (6 + up.clip(0) / 24)) ** 2)
            puff *= (up > 10) * np.clip((s * 330 - up) / 60, 0, 1)
            puff *= np.exp(-up.clip(0) / 170) * (0.5 + 0.7 * DICE)
            ink += puff[..., None] * (128, 130, 142)
        spark = np.exp(-((t - on + 0.12) / 0.08) ** 2)
        if spark > 0.02:
            # the match touches the wick
            far = np.hypot(X - x, Y - top + 14)
            star = far < 14 + 34 * spark * DICE
            ink[star] = np.maximum(ink[star], spark * 240)

    # 8. gold dust turns slowly in the dark
    for a, b, c, d in DUST:
        px = (a + 0.02 * np.sin(t * (0.4 + c) + d * 6)) * COLS
        py = (b - t * (0.006 + 0.012 * c)) % 0.9 * ROWS
        r, q = int(py), int(px) % COLS
        if not PAINT[r, q].any():
            shine = 0.3 + np.sin(t * (1 + 2 * d) + a * 40) ** 2
            tint = 26 + 24 * power.sum()
            ink[r, q] += shine * tint * np.array((1.0, 0.8, 0.5))

    # 9. shadows end in black at the end of the song
    ink = np.clip(ink, 0, 255) * (1 - smooth((t - 14.5) / 0.45))
    light = ink.max(2) / 255
    level = light ** 0.75 * (len(RAMP) - 1)
    level += (DICE - 0.5) * 5 * light
    level = np.clip(level, light > 0.03, len(RAMP) - 1)
    return RAMP[level.astype(int)], ink


def play():
    # 10. run me: zoom your terminal out until 180 x 99 fits
    os.system("")
    start = time.time()
    while True:
        scr, ink = draw((time.time() - start) % SECONDS)
        out, last = "\033[H", None
        for row, cols in zip(scr, ink.astype(int) // 24 * 24):
            for ch, (r, g, b) in zip(row, cols.tolist()):
                if (r, g, b) != last:
                    last = r, g, b
                    out += f"\033[38;2;{r};{g};{b}m"
                    out += f"\033[48;2;{r // 2};{g // 2};{b // 2}m"
                out += ch
            out += "\n"
        sys.stdout.write(out)
        sys.stdout.flush()


if __name__ == "__main__":
    play()

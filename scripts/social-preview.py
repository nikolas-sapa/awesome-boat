#!/usr/bin/env python3
"""Render assets/social-preview.png (1280x640): dithered ocean-blue pixel scene.

Procedural, stdlib + Pillow. Deterministic: same seed -> same image, so a
regenerate never produces a surprise diff. Palette and ordered Bayer dithering
in the vein of 1-bit-era sea scenes: dusk sky bands, dithered horizon,
pixel boats on a swell, "awesome boat" in chunky pixel type.
"""
from PIL import Image, ImageDraw

W, H = 1280, 640
SEED = 20261218

# dusk-over-ocean palette, dark to light
SKY = [(12, 24, 58), (18, 36, 78), (26, 52, 104), (38, 74, 138), (58, 106, 172), (86, 142, 198)]
SEA = [(8, 18, 44), (12, 26, 58), (18, 38, 78), (26, 54, 100)]
INK = (222, 234, 248)      # moonlight / text
SAIL = (238, 242, 248)
HULL = (26, 20, 16)

BAYER4 = [[0, 8, 2, 10],
          [12, 4, 14, 6],
          [3, 11, 1, 9],
          [15, 7, 13, 5]]

def mulberry(seed):
    def nxt():
        nonlocal seed
        seed = (seed + 0x6D2B79F5) & 0xFFFFFFFF
        t = seed
        t = (t ^ (t >> 15)) * (t | 1) & 0xFFFFFFFF
        t = (t ^ (t + (t ^ (t >> 7)) * (t | 61) & 0xFFFFFFFF)) & 0xFFFFFFFF
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 2**32
    return nxt

def band_gradient(y, top_y, bot_y, ramp):
    """Pick a colour from `ramp` by vertical position, with 4x4 Bayer dithering between bands."""
    pos = (y - top_y) / max(1, bot_y - top_y)
    pos = min(max(pos, 0.0), 0.999)
    f = pos * (len(ramp) - 1)
    i = int(f)
    frac = f - i
    threshold = BAYER4[y % 4][0 % 4] / 16.0  # column-free: horizontal bands
    return ramp[i + 1] if frac > threshold else ramp[i]

def draw_boat(d, x, y, s, rng):
    """A small pixel boat: hull, mast, sail. (x, y) is the waterline centre."""
    hull_w = 14 * s
    d.rectangle([x - hull_w // 2, y - 2 * s, x + hull_w // 2, y + s], fill=HULL)
    d.polygon([(x - hull_w // 2, y - 2 * s), (x - hull_w // 2 + 2 * s, y + s),
               (x - hull_w // 2, y + s)], fill=HULL)
    d.rectangle([x, y - 12 * s, x + 1 * s, y - 2 * s], fill=HULL)  # mast
    if rng() > 0.25:  # most boats sail
        d.polygon([(x + 2 * s, y - 11 * s), (x + 2 * s, y - 3 * s), (x + 9 * s, y - 3 * s)],
                  fill=SAIL)
    else:
        d.polygon([(x - 2 * s, y - 11 * s), (x - 2 * s, y - 3 * s), (x - 8 * s, y - 3 * s)],
                  fill=SAIL)

def draw_font(d, text, x, y, px):
    """Chunky 5x7 pixel font, scaled by px. Returns width drawn."""
    G = {
        'a': ["01110","10001","10001","11111","10001","10001","10001"],
        'w': ["10001","10001","10001","10101","10101","10101","01010"],
        'e': ["11111","10000","10000","11110","10000","10000","11111"],
        's': ["01111","10000","10000","01110","00001","00001","11110"],
        'o': ["01110","10001","10001","10001","10001","10001","01110"],
        'm': ["10001","11011","10101","10101","10001","10001","10001"],
        'b': ["11110","10001","10001","11110","10001","10001","11110"],
        'd': ["01111","10001","10001","10001","10001","10001","01111"],
        't': ["11111","00100","00100","00100","00100","00100","00100"],
        'h': ["10001","10001","10001","11111","10001","10001","10001"],
        'c': ["01110","10001","10000","10000","10000","10001","01110"],
        'v': ["10001","10001","10001","10001","10001","01010","00100"],
        'y': ["10001","10001","01010","00100","00100","00100","00100"],
        '.': ["00000","00000","00000","00000","00000","01100","01100"],
        ' ': ["00000","00000","00000","00000","00000","00000","00000"],
    }
    cx = x
    for ch in text:
        g = G[ch]
        for gy, row in enumerate(g):
            for gx, bit in enumerate(row):
                if bit == "1":
                    d.rectangle([cx + gx * px, y + gy * px,
                                 cx + (gx + 1) * px - 1, y + (gy + 1) * px - 1], fill=INK)
        cx += 6 * px
    return cx - x

def main():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    horizon = 400
    rng = mulberry(SEED)

    # sky: dithered dusk bands
    for y in range(horizon):
        c = band_gradient(y, 0, horizon, SKY)
        d.line([(0, y), (W, y)], fill=c)
    # moon with dithered halo
    mx, my = 1020, 110
    for dy in range(-46, 47):
        for dx in range(-46, 47):
            r2 = dx * dx + dy * dy
            if r2 <= 30 ** 2:
                d.point((mx + dx, my + dy), fill=INK)
            elif r2 <= 46 ** 2 and rng() < 0.35 * (1 - r2 / (46 ** 2 + 1)):
                d.point((mx + dx, my + dy), fill=(60, 96, 150))
    # sea: dithered bands, slightly noisy
    for y in range(horizon, H):
        c = band_gradient(y, horizon, H, SEA)
        if rng() < 0.03:
            c = SEA[min(len(SEA) - 1, SEA.index(c) + 1)]
        d.line([(0, y), (W, y)], fill=c)
    # sparkle path under the moon
    for y in range(horizon, H, 3):
        spread = 6 + (y - horizon) // 8
        for _ in range(2):
            sx = mx + int((rng() * 2 - 1) * spread)
            if rng() < 0.6:
                d.point((sx, y), fill=(140, 176, 216))
    # gentle swell lines
    for y in range(horizon + 8, H, 22):
        x = int(rng() * 200) - 100
        while x < W:
            d.line([(x, y + int(rng() * 2)), (x + int(30 + rng() * 60), y)], fill=SEA[0])
            x += int(80 + rng() * 140)
    # boats: two close, one far
    draw_boat(d, 380, 470, 3, rng)
    draw_boat(d, 560, 520, 4, rng)
    draw_boat(d, 180, 432, 2, rng)
    # pixel gulls
    for gx, gy in ((760, 150), (820, 130), (890, 165)):
        for i in range(6):
            d.point((gx - 6 + i, gy - abs(3 - i)), fill=INK)
            d.point((gx - 6 + i, gy - abs(3 - i) + 1), fill=INK)
    # title
    draw_font(d, "awesome", 96, 96, 8)
    draw_font(d, "boat", 96, 172, 8)
    # subtitle
    draw_font(d, "the boat.dev ecosystem", 96, 250, 3)

    out = ROOT / "assets" / "social-preview.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG")
    print(f"OK {out.relative_to(ROOT)} ({out.stat().st_size} bytes)")

ROOT = __import__("pathlib").Path(__file__).resolve().parent.parent

if __name__ == "__main__":
    main()

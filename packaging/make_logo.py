"""Draw The Lexicon's pixel-art "L" logo in the BitcoinVersus.tech style.

Neon-green blocky glyph with pale-yellow highlights and darker green edges,
a dark stair-stepped halo, a soft bloom, and green scanlines that fade
toward the edges. Each size is drawn natively (no blurry downscaling).

    python packaging/make_logo.py        # writes the PNG/ICO files below
"""

import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
# The "L", in blocks relative to its own top-left: a 5-wide stem and a 5-tall
# foot, with outer corners clipped one block so the edges stair-step.
_L = ({(x, y) for x in range(0, 5) for y in range(0, 23)} |
      {(x, y) for x in range(0, 14) for y in range(18, 23)}) - {(0, 0), (4, 0), (0, 22), (13, 22), (13, 18)}
L_W, L_H = 14, 23

BASE = (20, 14, 26)          # purple-black between the scanlines
EDGE_BG = (44, 22, 40)       # purple toward the edges
LINE = (56, 78, 64)          # grey-green scanline
HALO = (13, 10, 22)
OUTLINE = (4, 4, 7)
LIME = [(98, 245, 10), (108, 248, 14), (120, 238, 16), (90, 240, 4), (104, 250, 8), (126, 244, 22)]
HIGHLIGHT = (238, 255, 128)
EDGE = (38, 190, 32)
BLOOM = (70, 230, 40)


def _mix(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def _dilate(cells, radius):
    out = set(cells)
    for x, y in cells:
        for dx in range(-radius, radius + 1):
            for dy in range(-radius, radius + 1):
                if abs(dx) + abs(dy) <= radius + 1:      # rounded, stair-stepped
                    out.add((x + dx, y + dy))
    return out


def render(size, rounded=False, backdrop=None, grid=40):
    """Return an RGBA logo of `size` pixels drawn at that exact resolution.

    `grid` is how many glyph blocks span the image: smaller = bigger letter.
    """
    block = size / grid
    ox, oy = (grid - L_W) // 2 + 1, (grid - L_H + 1) // 2   # +1: optical centre of an L
    glyph = {(x + ox, y + oy) for x, y in _L}

    img = Image.new("RGB", (size, size), BASE)
    px = img.load()
    period = max(2, round(size / 48))
    line_h = max(1, round(period * 0.62))
    c = (size - 1) / 2
    for y in range(size):
        for x in range(size):
            r = (((x - c) ** 2 + (y - c) ** 2) ** 0.5) / (size / 2)
            bg = _mix(BASE, EDGE_BG, (r - 0.5) / 0.6)
            if y % period < line_h:
                bg = _mix(bg, LINE, 1.0 - max(0.0, r - 0.45) * 1.6)
            px[x, y] = bg

    draw = ImageDraw.Draw(img)

    def box(x, y):
        x0, y0 = round(x * block), round(y * block)
        return [x0, y0, max(x0, round((x + 1) * block) - 1), max(y0, round((y + 1) * block) - 1)]

    def cell(x, y, colour):
        draw.rectangle(box(x, y), fill=colour)

    # Bloom first, so the scanlines just outside the halo pick up a green glow.
    glow = Image.new("L", (size, size), 0)
    gdraw = ImageDraw.Draw(glow)
    for x, y in glyph:
        gdraw.rectangle(box(x, y), fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(max(1.0, block * 3.2)))
    img = Image.composite(Image.new("RGB", img.size, BLOOM), img,
                          glow.point(lambda v: min(255, int(v * 0.9))))
    draw = ImageDraw.Draw(img)

    # Dark, slightly ragged halo, heavier to the lower right like a cast shadow.
    rng = random.Random(21)
    halo = _dilate(glyph, 2) | _dilate({(x + 1, y + 1) for x, y in glyph}, 2)
    edge_cells = [c for c in halo if any((c[0] + dx, c[1] + dy) not in halo
                                         for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for cx, cy in edge_cells:
        roll = rng.random()
        if roll < 0.22:
            halo.discard((cx, cy))
        elif roll > 0.80:
            halo.add((cx + rng.choice((-1, 1)), cy))
    for x, y in halo:
        if 0 <= x < grid and 0 <= y < grid:
            cell(x, y, HALO)
    for x, y in _dilate(glyph, 0) | {(x + 1, y + 1) for x, y in glyph}:   # crisp outline
        cell(x, y, OUTLINE)

    rng = random.Random(69)
    for x, y in sorted(glyph):
        colour = rng.choice(LIME)
        if (x - 1, y) not in glyph or (x, y - 1) not in glyph:
            colour = HIGHLIGHT
        if (x + 1, y) not in glyph or (x, y + 1) not in glyph:
            colour = EDGE if colour != HIGHLIGHT else _mix(HIGHLIGHT, EDGE, 0.45)
        cell(x, y, colour)

    out = img.convert("RGBA")
    if rounded:
        scale = 4
        mask = Image.new("L", (size * scale, size * scale), 0)
        ImageDraw.Draw(mask).rounded_rectangle(
            [0, 0, size * scale - 1, size * scale - 1], radius=round(size * scale * 0.2), fill=255)
        mask = mask.resize((size, size), Image.LANCZOS)
        out.putalpha(mask)
        if backdrop is not None:
            flat = Image.new("RGBA", out.size, backdrop + (255,))
            out = Image.alpha_composite(flat, out)
    return out


def main():
    render(512).convert("RGB").save(HERE / "lexicon_logo.png")              # square artwork
    render(256, rounded=True, grid=34).save(HERE / "lexicon_icon.png")      # window icon
    render(52, rounded=True, backdrop=(7, 9, 10), grid=30).convert("RGB").save(HERE / "lexicon_mark.png")
    sizes = [16, 24, 32, 48, 64, 128, 256]
    frames = [render(s, rounded=True, grid=34 if s > 64 else 28) for s in sizes]
    frames[-1].save(HERE / "Lexicon.ico", sizes=[(s, s) for s in sizes], append_images=frames[:-1])


if __name__ == "__main__":
    main()

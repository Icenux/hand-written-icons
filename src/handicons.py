#!/usr/bin/env python3
"""Geometry and pencil-stroke renderer for the "hand-drawn" icons: wobbly lines, overshoots, double strokes.
This is the library the icon definitions (defs_*.py) are built on.

  pencil(paths, seed)       the wobbly strokes of an icon (deterministic for a given seed)
  svg_parts(paths, seed)    SVG paint attributes + <path> elements (used for files, sprites and JS strings)
  draw(paths, seed)         PNG preview (cairo surface); cairo is only needed for previews, not for the SVG output
"""
import math
import random

import svgmin

S = 96  # canvas size
COLOR = "#00d966"  # the green of the colour variant (rgb 0%, 85%, 40%)
# every path is drawn twice: (stroke width, wobble amplitude, opacity) – main stroke, second thinner pencil "pass"
PASSES = ((4.4, 1.1, 1.0), (2.2, 1.6, 0.55))
PASS_CLASSES = ("hw-main", "hw-sub")


# ---------- geometry ----------
def line(a, b, ov=3):
    (x0, y0), (x1, y1) = a, b
    d = math.hypot(x1 - x0, y1 - y0) or 1
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    return [(x0 - ux * ov, y0 - uy * ov), (x1 + ux * ov, y1 + uy * ov)]


def arc(cx, cy, rx, ry, a0, a1, n=28):
    return [(cx + rx * math.cos(a0 + (a1 - a0) * i / n),
             cy + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def circle(cx, cy, rx, ry=None, start=-2.0):
    # overshoot: the circle is not closed exactly, the end runs past the start
    return arc(cx, cy, rx, ry or rx, start, start + 2 * math.pi + 0.55)


def poly(pts, closed=False):
    pts = list(pts)
    if closed:
        pts = pts + [pts[0], pts[1]]  # overshoot past the first corner
    return pts


def rrect(x, y, w, h, r):
    p = []
    p += arc(x + w - r, y + r, r, r, -math.pi / 2, 0, 5)
    p += arc(x + w - r, y + h - r, r, r, 0, math.pi / 2, 5)
    p += arc(x + r, y + h - r, r, r, math.pi / 2, math.pi, 5)
    p += arc(x + r, y + r, r, r, math.pi, 1.5 * math.pi, 6)
    return p + [p[0], p[1]]  # close with the top edge, with overshoot (the top edge used to be missing)


# ---------- rendering ----------
def smooth(pts, rnd, amp):
    # smooth: points every ~5 px + random offset (slowly varying)
    dense = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 5))
        for i in range(n):
            t = i / n
            dense.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
    dense.append(pts[-1])
    ox = oy = 0.0
    out = []
    for x, y in dense:
        ox = ox * 0.7 + rnd.uniform(-amp, amp)
        oy = oy * 0.7 + rnd.uniform(-amp, amp)
        out.append((x + ox, y + oy))
    return out


def pencil(paths, seed):
    """Yields (pass index, points) for every stroke in drawing order. The random sequence depends only on the seed."""
    rnd = random.Random(seed)
    for pts in paths:
        for k, (_, amp, _) in enumerate(PASSES):
            p = smooth(pts, rnd, amp)
            if len(p) >= 2:
                yield k, p


def segments(p):
    """Rounded stroke: a quadratic curve through the segment midpoints (control point = the wobbly point itself).
    Yields ("M", pt), ("Q", control, end), ("L", pt)."""
    yield "M", p[0]
    for i in range(1, len(p) - 1):
        yield "Q", p[i], ((p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2)
    yield "L", p[-1]


def stroke_d(p):
    """SVG path data of one stroke (minified)."""
    return svgmin.minify_d(" ".join(cmd + " ".join(f"{x!r} {y!r}" for x, y in pts) for cmd, *pts in segments(p)))


def svg_parts(paths, seed, color=COLOR, classes=False):
    """(paint attributes for the root/symbol, <path> elements). With classes=True every path gets hw-main / hw-sub,
    so stroke width, colour and opacity can be changed from a stylesheet (see build_ui.STYLE_CSS)."""
    out = []
    for k, p in pencil(paths, seed):
        w, _, a = PASSES[k]
        attrs = (f' class="{PASS_CLASSES[k]}"' if classes else "") + f' stroke-width="{w:g}"'
        if a != 1:
            attrs += f' stroke-opacity="{a:g}"'
        out.append(f'<path{attrs} d="{stroke_d(p)}"/>')
    paint = f'fill="none" stroke="{color}" stroke-linecap="round" stroke-linejoin="round"'
    return paint, "\n".join(out)


def svg_doc(paths, seed, color=COLOR, size=S, classes=False, extra=""):
    """Complete standalone SVG document (viewBox 0 0 96 96)."""
    paint, body = svg_parts(paths, seed, color, classes)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {S} {S}"{extra} {paint}>\n'
            f"{body}\n</svg>\n")


def draw(paths, seed):
    """PNG preview of an icon in the colour variant (needs pycairo)."""
    import cairo

    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
    ctx = cairo.Context(surf)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    rgb = tuple(int(COLOR[i:i + 2], 16) / 255 for i in (1, 3, 5))
    for k, p in pencil(paths, seed):
        w, _, a = PASSES[k]
        ctx.set_source_rgba(*rgb, a)
        ctx.set_line_width(w)
        for cmd, *pts in segments(p):
            if cmd == "M":
                ctx.move_to(*pts[0])
            elif cmd == "Q":  # cairo has only cubic curves: the exact cubic form of the quadratic one
                (x0, y0), ((cx, cy), (x, y)) = ctx.get_current_point(), pts
                ctx.curve_to(x0 + 2 / 3 * (cx - x0), y0 + 2 / 3 * (cy - y0),
                             x + 2 / 3 * (cx - x), y + 2 / 3 * (cy - y), x, y)
            else:
                ctx.line_to(*pts[0])
        ctx.stroke()
    return surf


# ---------- icons ----------
def gear():
    pts = []
    n = 8
    for i in range(n * 2):
        a0 = math.pi * 2 * i / (n * 2)
        r = 32 if i % 2 == 0 else 23
        pts.append((48 + r * math.cos(a0), 48 + r * math.sin(a0)))
        pts.append((48 + r * math.cos(a0 + math.pi / (n * 2) * 0.9),
                    48 + r * math.sin(a0 + math.pi / (n * 2) * 0.9)))
    return [poly(pts, True), circle(48, 48, 10)]


def arrowhead(cx, cy, r, ang, size=9, cw=True):
    x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
    tx, ty = (-math.sin(ang), math.cos(ang)) if cw else (math.sin(ang), -math.cos(ang))
    out = []
    for da in (0.6, -0.6):
        ca, sa = math.cos(da), math.sin(da)
        bx, by = -tx * ca + ty * sa, -tx * sa - ty * ca
        out.append([(x + bx * size, y + by * size), (x, y)])
    return out


ICONS = {
    # categories
    "graphics": [line((68, 16), (34, 50)), poly([(34, 50), (24, 52), (18, 64), (14, 76), (28, 72), (38, 64), (42, 54)], True),
                poly([(12, 86), (28, 90), (46, 84), (66, 90), (84, 84)])],
    "games": [rrect(10, 28, 76, 42, 18), line((22, 49), (38, 49)), line((30, 41), (30, 57)),
            circle(62, 43, 4), circle(72, 55, 4)],
    "internet": [circle(48, 48, 34), arc(48, 48, 14, 34, 0, 6.9), line((14, 48), (82, 48)),
                 poly([(20, 30), (48, 35), (76, 30)]), poly([(20, 66), (48, 61), (76, 66)])],
    "office": [rrect(12, 32, 72, 46, 7), poly([(36, 32), (36, 20), (60, 20), (60, 32)]),
                 poly([(12, 52), (48, 58), (84, 52)]), rrect(43, 52, 10, 9, 2)],
    "multimedia": [rrect(10, 24, 76, 52, 9), poly([(40, 36), (40, 62), (62, 49)], True),
                   line((36, 24), (26, 10)), line((60, 24), (70, 10)), line((30, 84), (66, 84))],
    "settings": gear(),
    "tools": [line((22, 74), (56, 40)), arc(66, 30, 15, 15, 1.1, 1.1 + 5.0), circle(21, 75, 5)],
    "other": [circle(22, 48, 6), circle(48, 48, 6), circle(74, 48, 6),
                poly([(14, 66), (36, 72), (62, 66), (82, 72)])],
    "system": [rrect(10, 16, 76, 50, 8), line((48, 66), (48, 78)), line((28, 80), (68, 80)),
               poly([(24, 31), (38, 41), (24, 51)]), line((44, 53), (62, 53))],
    "education": [poly([(48, 22), (86, 40), (48, 58), (10, 40)], True),
                   poly([(28, 50), (28, 68), (48, 76), (68, 68), (68, 50)]),
                   line((86, 40), (86, 62)), circle(86, 67, 3.5)],
    "development": [poly([(34, 28), (13, 48), (34, 68)]), poly([(62, 28), (83, 48), (62, 68)]), line((55, 22), (41, 74))],
    # power
    "suspend": [arc(46, 50, 30, 30, -0.35, 4.0), arc(62, 42, 22, 22, 3.15 + 0.35, 5.8)[::-1][:0] or [],
              poly([(62, 22), (62, 30)]), poly([(58, 26), (66, 26)])],
    "hibernate": [line((48, 14), (48, 82)), line((19, 31), (77, 65)), line((19, 65), (77, 31)),
                   poly([(40, 22), (48, 30), (56, 22)]), poly([(40, 74), (48, 66), (56, 74)])],
    "shutdown": [arc(48, 54, 28, 28, -0.9, -0.9 + 4.9), line((48, 14), (48, 52))],
    "restart": [arc(48, 48, 28, 28, 0.35, 5.2)] + arrowhead(48, 48, 28, 5.2, 11),
    "lock": [rrect(20, 44, 56, 38, 7), arc(48, 44, 17, 22, math.pi, 2 * math.pi),
                 circle(48, 61, 4.5), line((48, 65), (48, 73))],
    "logout": [poly([(42, 16), (18, 16), (18, 80), (42, 80)]), line((34, 48), (80, 48)),
                 poly([(66, 33), (81, 48), (66, 63)])],
    # Bitwarden
    "sync": [arc(48, 48, 28, 28, 0.25, 2.95)] + arrowhead(48, 48, 28, 2.95, 10)
            + [arc(48, 48, 28, 28, 3.4, 6.1)] + arrowhead(48, 48, 28, 6.1, 10),
    "generate": [rrect(16, 16, 64, 64, 13), circle(34, 34, 3.5), circle(62, 34, 3.5), circle(48, 48, 3.5),
                 circle(34, 62, 3.5), circle(62, 62, 3.5)],
    "add": [circle(48, 48, 34), line((48, 28), (48, 68)), line((28, 48), (68, 48))],
    "folder": [poly([(12, 26), (36, 26), (45, 37), (84, 37), (84, 76), (12, 76)], True), line((12, 44), (84, 44), 2)],
    "nofolder": [poly([(12, 26), (36, 26), (45, 37), (84, 37), (84, 76), (12, 76)], True), line((16, 84), (82, 18), 2)],
    "search": [circle(42, 42, 24), line((60, 60), (84, 84))],
    "item": [poly([(48, 12), (82, 24), (80, 54), (48, 84), (16, 54), (14, 24)], True),
             circle(48, 38, 7), line((48, 45), (48, 62))],
    "user": [circle(48, 32, 15), arc(48, 86, 32, 34, math.pi, 2 * math.pi)],
    "password": [circle(28, 48, 15), circle(26, 48, 4), line((43, 48), (84, 48)),
                 line((68, 48), (68, 62)), line((79, 48), (79, 58))],
    "totp": [circle(48, 48, 34), line((48, 48), (48, 24)), line((48, 48), (66, 58)), line((48, 12), (48, 17), 1)],
    "edit": [poly([(62, 14), (82, 34), (36, 80), (14, 84), (18, 62)], True), line((52, 24), (72, 44)),
             line((24, 70), (30, 76), 1)],
    "delete": [line((16, 28), (80, 28)), poly([(38, 28), (38, 17), (58, 17), (58, 28)]),
               poly([(24, 28), (30, 82), (66, 82), (72, 28)]), line((41, 40), (42, 70), 1), line((55, 40), (54, 70), 1)],
}

# crescent moon: from the intersections of two circles (computed exactly)
def crescent():
    c1, r1 = (44, 50), 30.0
    c2, r2 = (60, 40), 24.0
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    d = math.hypot(dx, dy)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(r1 * r1 - a * a, 0))
    mx, my = c1[0] + a * dx / d, c1[1] + a * dy / d
    p1 = (mx + h * dy / d, my - h * dx / d)
    p2 = (mx - h * dy / d, my + h * dx / d)
    ang1 = [math.atan2(p[1] - c1[1], p[0] - c1[0]) for p in (p1, p2)]
    ang2 = [math.atan2(p[1] - c2[1], p[0] - c2[0]) for p in (p1, p2)]
    # longer arc of circle 1 (outside circle 2) + shorter arc of circle 2 inside circle 1
    def norm(a0, a1):
        while a1 <= a0:
            a1 += 2 * math.pi
        return a0, a1
    best = None
    for s in (0, 1):
        a0, a1 = norm(ang1[s], ang1[1 - s])
        mid = (a0 + a1) / 2
        px, py = c1[0] + r1 * math.cos(mid), c1[1] + r1 * math.sin(mid)
        if math.hypot(px - c2[0], py - c2[1]) > r2:
            best = (s, a0, a1)
    s, a0, a1 = best
    outer = arc(c1[0], c1[1], r1, r1, a0, a1 + 0.1, 30)
    b0, b1 = norm(ang2[1 - s], ang2[s])
    for lo, hi in ((b0, b1), (b1 - 2 * math.pi, b0)):
        mid = (lo + hi) / 2
        px, py = c2[0] + r2 * math.cos(mid), c2[1] + r2 * math.sin(mid)
        if math.hypot(px - c1[0], py - c1[1]) < r1:
            inner = arc(c2[0], c2[1], r2, r2, lo, hi, 24)
    return [outer + inner[::-1]]


ICONS["suspend"] = crescent() + [poly([(70, 16), (70, 28)]), poly([(64, 22), (76, 22)])]

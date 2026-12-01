#!/usr/bin/env python3
"""16 px variant: coordinates scaled to a 16×16 grid, ~1 px stroke, vertices snapped to pixels.

  .venv/bin/python build_16.py [--out DIR]
Writes <out>/theme/HandWritten/16/<context>/<name>.svg (+ -symbolic.svg), viewBox 0 0 16 16.
Hand-drawn look: vertices are snapped to half pixels with a slight deterministic offset.
"""
import os
import random
import sys
import zlib

from shapely.geometry import LineString
from shapely.ops import unary_union

import defs_16
import defs_desktop as dd

from paths import OUT

THEME = os.path.join(OUT, "theme", "HandWritten")
K = 16 / 96
STROKE = 1.15
SYM_STROKE = 1.35
COLOR = "#00d966"
SYM = "#bebebe"


def pts16(path, rnd):
    ls = LineString([(x * K, y * K) for x, y in path]).simplify(0.16, preserve_topology=False)
    out = []
    for x, y in ls.coords:
        jx, jy = rnd.uniform(-0.18, 0.18), rnd.uniform(-0.18, 0.18)
        out.append((round(x + jx - 0.5) + 0.5, round(y + jy - 0.5) + 0.5))
    # drop neighbouring duplicate points after snapping
    clean = [out[0]] + [p for a, p in zip(out, out[1:]) if p != a]
    return clean


def color_svg(paths, seed):
    rnd = random.Random(seed)
    d = []
    for p in paths:
        pp = pts16(p, rnd)
        if len(pp) < 2:
            pp = pp * 2
        d.append("M" + " L".join(f"{x:g} {y:g}" for x, y in pp))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">'
            f'<path fill="none" stroke="{COLOR}" stroke-width="{STROKE}" stroke-linecap="round" '
            f'stroke-linejoin="round" d="{" ".join(d)}"/></svg>\n')


def ring(coords):
    c = list(coords)
    return "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in c[:-1]) + " Z"


def symbolic_svg(paths, seed):
    rnd = random.Random(seed)
    shapes = []
    for p in paths:
        pp = pts16(p, rnd)
        if len(pp) < 2:
            pp = pp * 2
        shapes.append(LineString(pp).buffer(SYM_STROKE / 2, quad_segs=4))
    g = unary_union(shapes).simplify(0.02)
    polys = [g] if g.geom_type == "Polygon" else list(g.geoms)
    d = " ".join(ring(pg.exterior.coords) + "".join(" " + ring(r.coords) for r in pg.interiors) for pg in polys)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">'
            f'<path fill="{SYM}" fill-rule="evenodd" d="{d}"/></svg>\n')


def main():
    out = THEME
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    n = 0
    for ctx, icons in dd.CONTEXTS.items():
        d = os.path.join(out, "16", ctx)
        os.makedirs(d, exist_ok=True)
        for name, paths in icons.items():
            seed = zlib.crc32(name.encode())
            paths = defs_16.DETAIL16.get(name, paths)
            open(os.path.join(d, name + ".svg"), "w").write(color_svg(paths, seed))
            open(os.path.join(d, name + "-symbolic.svg"), "w").write(symbolic_svg(paths, seed))
            n += 1
    print(n, "icons (16 px) ->", os.path.join(out, "16"))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Fixed sizes (16, 22, 24, 32 px, see theme_layout.FIXED): coordinates scaled to the pixel grid, ~1 px stroke,
vertices snapped to pixels, so the small icons stay sharp instead of being a blurred scalable SVG.

  .venv/bin/python build_fixed.py [--out DIR]
Writes <out>/<size>/<context>/<name>.svg (+ -symbolic.svg), viewBox 0 0 <size> <size>; aliases are symlinks.
Hand-drawn look: vertices are snapped to half pixels with a slight deterministic offset.
Up to theme_layout.DETAIL_MAX px the hand-simplified drawings of defs_16 replace dense icons.
"""
import os
import random
import sys

from shapely.geometry import LineString
from shapely.ops import unary_union

import defs_16
import defs_desktop as dd
import handicons as h
import theme_layout as tl

from paths import OUT

THEME = os.path.join(OUT, "theme", tl.THEME_NAME)


def snapped(path, rnd, k):
    ls = LineString([(x * k, y * k) for x, y in path]).simplify(0.16, preserve_topology=False)
    out = []
    for x, y in ls.coords:
        jx, jy = rnd.uniform(-0.18, 0.18), rnd.uniform(-0.18, 0.18)
        out.append((round(x + jx - 0.5) + 0.5, round(y + jy - 0.5) + 0.5))
    # drop neighbouring duplicate points after snapping
    clean = [out[0]] + [p for a, p in zip(out, out[1:]) if p != a]
    return clean if len(clean) > 1 else clean * 2


def color_svg(paths, seed, size):
    rnd = random.Random(seed)
    d = ["M" + " L".join(f"{x:g} {y:g}" for x, y in snapped(p, rnd, size / h.S)) for p in paths]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
            f'<path fill="none" stroke="{h.COLOR}" stroke-width="{tl.FIXED[size][0]}" stroke-linecap="round" '
            f'stroke-linejoin="round" d="{" ".join(d)}"/></svg>\n')


def ring(coords):
    c = list(coords)
    return "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in c[:-1]) + " Z"


def symbolic_svg(paths, seed, size):
    rnd = random.Random(seed)
    sw = tl.FIXED[size][1]
    g = unary_union([LineString(snapped(p, rnd, size / h.S)).buffer(sw / 2, quad_segs=4) for p in paths]).simplify(0.02)
    polys = [g] if g.geom_type == "Polygon" else list(g.geoms)
    d = " ".join(ring(pg.exterior.coords) + "".join(" " + ring(r.coords) for r in pg.interiors) for pg in polys)
    return tl.symbolic_svg(size, d)


def main():
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else THEME
    alias = tl.aliases()
    n = 0
    for size in tl.FIXED:
        for ctx, icons in dd.CONTEXTS.items():
            d = os.path.join(out, str(size), ctx)
            os.makedirs(d, exist_ok=True)
            for name, paths in icons.items():
                for suf in ("", "-symbolic"):
                    target = os.path.join(d, name + suf + ".svg")
                    if name in alias:
                        tl.symlink(tl.link_target(ctx, *alias[name], suf), target)
                        continue
                    p = defs_16.DETAIL16.get(name, paths) if size <= tl.DETAIL_MAX else paths
                    svg = (symbolic_svg if suf else color_svg)(p, tl.seed_of(name), size)
                    with open(target, "w") as f:
                        f.write(svg)
                n += 1
    print(n, f"icons in fixed sizes {', '.join(map(str, tl.FIXED))} px ->", out)


if __name__ == "__main__":
    main()

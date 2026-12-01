#!/usr/bin/env python3
"""Builds the HandWritten icon theme.

  .venv/bin/python build_theme.py              -> theme/HandWritten/ (colour + symbolic SVG, fixed sizes, index.theme)
  .venv/bin/python build_theme.py --sheet X    -> also writes an overview (PNG) to file X

Colour variant: green strokes (handicons.svg_doc). Symbolic variant (<name>-symbolic.svg):
strokes converted to filled outlines in colour #bebebe, which GTK/KDE recolour to match the theme (theme_layout).
Identical drawings are written once, the other names are symlinks (theme_layout.aliases).
Every icon has a fixed seed derived from its name, so the output is identical on every build.
"""
import os
import random
import sys

from shapely.geometry import LineString
from shapely.ops import unary_union

import defs_desktop as dd
import handicons as h
import svgmin
import theme_layout as tl

from paths import OUT

THEME = os.path.join(OUT, "theme", tl.THEME_NAME)
SYM_WIDTH = 5.6  # stroke width of the symbolic variant (the colour one uses 4.4); about 0.9 px at 16 px
seed_of = tl.seed_of


def color_svg(paths, seed, target):
    with open(target, "w", encoding="utf-8") as f:
        f.write(h.svg_doc(paths, seed))


def chaikin(p, rounds=2):
    for _ in range(rounds):
        q = [p[0]]
        for (x0, y0), (x1, y1) in zip(p, p[1:]):
            q.append((0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1))
            q.append((0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1))
        q.append(p[-1])
        p = q
    return p


def symbolic_geom(paths, seed):
    rnd = random.Random(seed)
    shapes = []
    for pts in paths:
        p = h.smooth(pts, rnd, 0.9)
        if len(p) < 2:
            continue
        shapes.append(LineString(chaikin(p)).buffer(SYM_WIDTH / 2, quad_segs=8))
    return unary_union(shapes).simplify(0.12)


def ring_d(coords):
    """Closed outline as a smooth curve (Catmull-Rom → cubic Bézier segments)."""
    c = list(coords)[:-1]
    n = len(c)
    if n < 4:
        return "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in c) + " Z"
    d = [f"M{c[0][0]:.2f} {c[0][1]:.2f}"]
    for i in range(n):
        p0, p1, p2, p3 = c[(i - 1) % n], c[i], c[(i + 1) % n], c[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {p2[0]:.2f} {p2[1]:.2f}")
    return "".join(d) + "Z"


def geom_d(g):
    polys = [g] if g.geom_type == "Polygon" else list(g.geoms)
    parts = []
    for pg in polys:
        parts.append(ring_d(pg.exterior.coords))
        parts += [ring_d(r.coords) for r in pg.interiors]
    return " ".join(parts)


def symbolic_svg(paths, seed, target):
    d = svgmin.minify_d(geom_d(symbolic_geom(paths, seed)))
    with open(target, "w") as f:
        f.write(tl.symbolic_svg(h.S, d))


def index_theme():
    fixed = [s for s in tl.FIXED]
    dirs = [f"{s}/{c}" for s in fixed for c in dd.CONTEXTS] + [f"scalable/{c}" for c in dd.CONTEXTS]
    out = ["[Icon Theme]", f"Name={tl.THEME_NAME}", "Comment=Hand-written icons (generated, green strokes)",
           f"Inherits={tl.INHERITS}", "FollowsColorScheme=true", "Example=folder",
           "Directories=" + ",".join(dirs), ""]
    for s in fixed:
        for c in dd.CONTEXTS:
            out += [f"[{s}/{c}]", f"Size={s}", "Type=Fixed", f"Context={dd.CONTEXT_NAMES[c]}", ""]
    for c in dd.CONTEXTS:
        out += [f"[scalable/{c}]", "Size=48", "MinSize=16", "MaxSize=512", "Type=Scalable",
                f"Context={dd.CONTEXT_NAMES[c]}", ""]
    return "\n".join(out)


def sheet(path, only=None):
    import cairo  # previews only

    alias = tl.aliases()
    items = [(c, n, p) for c, d in dd.CONTEXTS.items() for n, p in d.items() if only in (None, dd.ORIGIN[n])]
    cols, cell, pad = 8, 96, 26
    rows = (len(items) + cols - 1) // cols
    W = cols * (cell + pad) + pad
    Hh = rows * 2 * (cell + 30) + pad
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, Hh)
    ctx = cairo.Context(surf)
    ctx.set_source_rgb(0.07, 0.07, 0.07)
    ctx.paint()
    ctx.select_font_face("monospace")
    ctx.set_font_size(9)
    for i, (c, n, paths) in enumerate(items):
        x = pad + (i % cols) * (cell + pad)
        y = pad // 2 + (i // cols) * 2 * (cell + 30)
        sd = seed_of(alias[n][1] if n in alias else n)
        ctx.set_source_surface(h.draw(paths, sd), x, y)
        ctx.paint()
        g = symbolic_geom(paths, sd)
        ctx.set_source_rgb(0.745, 0.745, 0.745)
        polys = [g] if g.geom_type == "Polygon" else list(g.geoms)
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        ctx.save()
        ctx.translate(x, y + cell + 8)
        for pg in polys:
            for ring in [pg.exterior, *pg.interiors]:
                cc = list(ring.coords)
                ctx.move_to(*cc[0])
                for pt in cc[1:]:
                    ctx.line_to(*pt)
                ctx.close_path()
        ctx.fill()
        ctx.restore()
        ctx.set_source_rgb(0.5, 0.5, 0.5)
        ctx.move_to(x, y + 2 * cell + 24)
        ctx.show_text(n[:16])
    surf.write_to_png(path)


def main():
    alias = tl.aliases()
    n = 0
    for ctx_name, icons in dd.CONTEXTS.items():
        d = os.path.join(THEME, "scalable", ctx_name)
        os.makedirs(d, exist_ok=True)
        for name, paths in icons.items():
            if name in alias:
                for suf in ("", "-symbolic"):
                    tl.symlink(tl.link_target(ctx_name, *alias[name], suf), os.path.join(d, name + suf + ".svg"))
            else:
                color_svg(paths, seed_of(name), os.path.join(d, name + ".svg"))
                symbolic_svg(paths, seed_of(name), os.path.join(d, name + "-symbolic.svg"))
            n += 1
    with open(os.path.join(THEME, "index.theme"), "w") as f:
        f.write(index_theme())
    print(f"{n} icons (colour + symbolic, {len(alias)} of them symlinked aliases) -> {THEME}")
    import build_fixed
    build_fixed.main()
    if "--sheet" in sys.argv:
        only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
        sheet(sys.argv[sys.argv.index("--sheet") + 1], only)


if __name__ == "__main__":
    main()

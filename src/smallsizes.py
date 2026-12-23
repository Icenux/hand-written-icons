#!/usr/bin/env python3
"""Preview of the finished SVGs at small sizes (16/24/32 px), magnified for the eye.

  .venv/bin/python smallsizes.py preview/small.png [color|symbolic]
"""
import os
import subprocess
import sys

import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import png as pngfile
from paths import OUT

THEME = os.path.join(OUT, "theme", "HandWritten", "scalable")
out = sys.argv[1]
kind = sys.argv[2] if len(sys.argv) > 2 else "symbolic"
only = sys.argv[3] if len(sys.argv) > 3 else None
if only:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import defs_desktop as dd
    names = {n for n, o in dd.ORIGIN.items() if o == only}
files = sorted((os.path.join(d, f) for d, _, fs in os.walk(THEME) for f in fs
                if f.endswith("-symbolic.svg") == (kind == "symbolic")
                and (not only or f.replace("-symbolic", "")[:-4] in names)))
Z = 4
sizes = (16, 24, 32)
cell_w = sum(s * Z for s in sizes) + 30
cols = 4  # cairo images can be at most 32767 px high
rows = (len(files) + cols - 1) // cols
img = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * cell_w, rows * (32 * Z + 6))
ctx = cairo.Context(img)
ctx.set_source_rgb(*(18 / 255,) * 3)
ctx.paint()
for i, f in enumerate(files):
    x0, y0 = (i % cols) * cell_w, (i // cols) * (32 * Z + 6)
    x = x0 + 4
    for s in sizes:
        png = subprocess.run(["rsvg-convert", "-w", str(s), "-h", str(s), f], capture_output=True).stdout
        pngfile.paste(ctx, png, x, y0, Z)
        x += s * Z + 8
img.write_to_png(out)
print(len(files), "files ->", out)

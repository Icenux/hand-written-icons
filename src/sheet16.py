#!/usr/bin/env python3
"""Overview of all icons at the real size of 16 px (and magnified 4×).

  .venv/bin/python sheet16.py preview/16px [color|symbolic] [icon_directory]
Creates <prefix>-actual.png (1:1) and <prefix>-x4.png.
"""
import os
import subprocess
import sys

import cairo

import png as pngfile

from paths import OUT
prefix = sys.argv[1]
kind = sys.argv[2] if len(sys.argv) > 2 else "color"
root = sys.argv[3] if len(sys.argv) > 3 else os.path.join(OUT, "theme", "HandWritten", "scalable")
files = sorted(os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs
               if f.endswith(".svg") and f.endswith("-symbolic.svg") == (kind == "symbolic"))
bg = (18 / 255,) * 3
cols = 24
def build(zoom, gap):
    cell = 16 * zoom + gap
    rows = (len(files) + cols - 1) // cols
    img = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * cell + gap, rows * cell + gap)
    ctx = cairo.Context(img)
    ctx.set_source_rgb(*bg)
    ctx.paint()
    for i, f in enumerate(files):
        png = subprocess.run(["rsvg-convert", "-w", "16", "-h", "16", f], capture_output=True).stdout
        pngfile.paste(ctx, png, gap + (i % cols) * cell, gap + (i // cols) * cell, zoom)
    return img
build(1, 8).write_to_png(prefix + "-actual.png")
build(4, 6).write_to_png(prefix + "-x4.png")
print(len(files), "icons ->", prefix + "-actual.png,", prefix + "-x4.png")

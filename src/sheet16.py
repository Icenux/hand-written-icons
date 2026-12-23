#!/usr/bin/env python3
"""Overview of all icons at the real size of 16 px (and magnified 4×).

  .venv/bin/python sheet16.py preview/16px [color|symbolic] [icon_directory]
Creates <prefix>-actual.png (1:1) and <prefix>-x4.png.
"""
import io
import os
import subprocess
import sys
from PIL import Image

from paths import OUT
prefix = sys.argv[1]
kind = sys.argv[2] if len(sys.argv) > 2 else "color"
root = sys.argv[3] if len(sys.argv) > 3 else os.path.join(OUT, "theme", "HandWritten", "scalable")
files = sorted(os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs
               if f.endswith(".svg") and f.endswith("-symbolic.svg") == (kind == "symbolic"))
bg = (18, 18, 18)
cols = 24
def build(zoom, gap):
    cell = 16 * zoom + gap
    rows = (len(files) + cols - 1) // cols
    img = Image.new("RGB", (cols * cell + gap, rows * cell + gap), bg)
    for i, f in enumerate(files):
        png = subprocess.run(["rsvg-convert", "-w", "16", "-h", "16", f], capture_output=True).stdout
        im = Image.open(io.BytesIO(png)).convert("RGBA")
        if zoom > 1:
            im = im.resize((16 * zoom, 16 * zoom), Image.NEAREST)
        img.paste(im, (gap + (i % cols) * cell, gap + (i // cols) * cell), im)
    return img
build(1, 8).save(prefix + "-actual.png")
build(4, 6).save(prefix + "-x4.png")
print(len(files), "icons ->", prefix + "-actual.png,", prefix + "-x4.png")

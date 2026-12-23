#!/usr/bin/env python3
"""Preview images for the README (docs/preview-ui.png, docs/preview-desktop.png).

  .venv/bin/python make_docs.py
"""
import os

import cairo

import defs_desktop as dd
import defs_ui as u
import handicons as h
import theme_layout as tl

from paths import ROOT

OUT = os.path.join(ROOT, "docs")

DESKTOP = """folder folder-open user-home user-trash document-save document-open edit-copy edit-find go-previous go-next view-refresh window-close
text-x-generic image-x-generic audio-x-generic video-x-generic application-pdf package-x-generic computer drive-harddisk input-keyboard printer
camera-photo audio-headphones battery-level-50-charging battery-low network-wireless-signal-good network-wired network-vpn bluetooth-active
audio-volume-high audio-volume-muted dialog-information dialog-warning dialog-error dialog-question mail-unread task-due security-high weather-clear
weather-few-clouds weather-storm face-smile face-wink face-angry emblem-favorite media-playback-start media-record view-fullscreen zoom-in
accessories-calculator applications-games applications-internet applications-multimedia applications-office preferences-system system-shutdown
system-lock-screen emoji-food emoji-nature airplane-mode night-light display-brightness""".split()


ALIAS = tl.aliases()


def seed(name):
    """Seed of the drawing as it is in the theme (aliases use the seed of their canonical icon)."""
    return tl.seed_of(ALIAS[name][1] if name in ALIAS else name)


def sheet(items, getter, path, cols, cell=96, pad=18, width=1100, seed=seed):
    rows = (len(items) + cols - 1) // cols
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * (cell + pad) + pad, rows * (cell + pad) + pad)
    c = cairo.Context(surf)
    c.set_source_rgb(0.04, 0.04, 0.04)
    c.paint()
    for i, n in enumerate(items):
        c.set_source_surface(h.draw(getter(n), seed(n)), pad + (i % cols) * (cell + pad), pad + (i // cols) * (cell + pad))
        c.paint()
    scale = width / surf.get_width()
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, width, round(surf.get_height() * scale))
    c = cairo.Context(out)
    c.scale(scale, scale)
    c.set_source_surface(surf, 0, 0)
    c.get_source().set_filter(cairo.FILTER_BEST)
    c.paint()
    out.write_to_png(path)
    print(path, (out.get_width(), out.get_height()), f"{os.path.getsize(path) / 1024:.0f} KB")


def main():
    os.makedirs(OUT, exist_ok=True)
    allp = {n: p for c in dd.CONTEXTS.values() for n, p in c.items()}
    names = [n for n in DESKTOP if n in allp]
    sheet(names, lambda n: allp[n], os.path.join(OUT, "preview-desktop.png"), cols=12)
    ui = sorted(u.UI)
    sheet(ui, lambda n: u.UI[n], os.path.join(OUT, "preview-ui.png"), cols=18, width=1400, seed=tl.seed_of)  # UI: own seeds


if __name__ == "__main__":
    main()

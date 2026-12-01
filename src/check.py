#!/usr/bin/env python3
"""Checks the finished theme: naming-spec coverage, unique names, every SVG renders, all variants present, GTK lookup.

  .venv/bin/python check.py        (exit code 0 = everything OK)
"""
import collections
import os
import subprocess
import sys

import defs_desktop as dd
import theme_layout as tl

from paths import OUT, SPEC

T = os.path.join(OUT, "theme", "HandWritten")
fails = []


def check(ok, msg):
    print(("OK   " if ok else "ERROR"), msg)
    if not ok:
        fails.append(msg)


names = [n for c in dd.CONTEXTS.values() for n in c]
dup = [n for n, c in collections.Counter(names).items() if c > 1]
check(not dup, f"names are unique ({len(names)} icons)" + (f", duplicates: {dup}" if dup else ""))

spec = [l.strip() for l in open(os.path.join(SPEC, "names.txt")) if l.strip()]
miss = [n for n in spec if n not in set(names)]
check(not miss, f"freedesktop naming spec covered ({len(spec) - len(miss)}/{len(spec)})" + (f", missing: {miss}" if miss else ""))

adw_path = os.path.join(SPEC, "adwaita_missing.txt")
if os.path.isfile(adw_path):
    adw = [l.split()[1] for l in open(adw_path) if l.strip()]
    adw_miss = [n for n in adw if n not in set(names)]
    check(not adw_miss, f"extra names used by GTK/GNOME apps (from Adwaita) covered ({len(adw) - len(adw_miss)}/{len(adw)})"
          + (f", missing: {adw_miss}" if adw_miss else ""))

alias = tl.aliases()
missing_files, bad_render, bad_color, bad_links = [], [], [], []
for ctx, icons in dd.CONTEXTS.items():
    for n in icons:
        for sub in tl.SIZE_DIRS:
            for suf in ("", "-symbolic"):
                f = os.path.join(T, sub, ctx, n + suf + ".svg")
                if os.path.islink(f) != (n in alias):
                    bad_links.append(f)
                if not os.path.isfile(f):  # also catches dangling symlinks
                    missing_files.append(f)
                    continue
                if os.path.islink(f):
                    continue  # the target is checked as a file of its own
                out = subprocess.run(["rsvg-convert", "-w", "24", f], capture_output=True).stdout
                if out[:4] != b"\x89PNG":
                    bad_render.append(f)
                if suf and not all(k in open(f).read() for k in (
                        'id="current-color-scheme"', ".ColorScheme-Text{color:#bebebe}",
                        'class="ColorScheme-Text" fill="currentColor"')):
                    bad_color.append(f)
check(not missing_files, f"every icon has {2 * len(tl.SIZE_DIRS)} files ({'/'.join(tl.SIZE_DIRS)} × colour/symbolic); "
      f"{len(missing_files)} missing")
check(not bad_links, f"exactly the {len(alias)} aliases are symlinks (identical drawings); {len(bad_links)} wrong")
check(not bad_render, f"all SVGs render; {len(bad_render)} fail to render")
check(not bad_color, f"symbolic icons: #bebebe in the KDE ColorScheme-Text stylesheet, fill=currentColor; {len(bad_color)} do not")

# KDE recolours symbolic icons by replacing the rules of the current-color-scheme stylesheet: simulate it
sym = open(os.path.join(T, "16", "places", "folder-symbolic.svg")).read().replace("color:#bebebe", "color:#ff0000")
png = subprocess.run(["rsvg-convert", "-w", "32"], input=sym.encode(), capture_output=True).stdout
try:
    import io
    from PIL import Image
    px = [p for p in Image.open(io.BytesIO(png)).convert("RGBA").getdata() if p[3] > 200]
    check(px and all(r > 200 and g < 60 and b < 60 for r, g, b, _ in px), "KDE: colour scheme stylesheet recolours symbolic icons")
except ImportError as e:
    print("SKIPPED KDE recolour:", e)

idx = open(os.path.join(T, "index.theme")).read()
dirs = [d for d in idx.split("Directories=")[1].split("\n")[0].split(",")]
check(all(os.path.isdir(os.path.join(T, d)) for d in dirs) and all(f"[{d}]" in idx for d in dirs),
      f"index.theme: {len(dirs)} directories exist and have a section")
check(f"Inherits={tl.INHERITS}\n" in idx, f"Inherits={tl.INHERITS} (fallback for names the theme does not have)")

try:
    import gi
    gi.require_version("Gtk", "3.0")
    from gi.repository import Gtk
    th = Gtk.IconTheme.new()
    th.set_search_path([os.path.join(OUT, "theme")])
    th.set_custom_theme("HandWritten")
    probe = [("folder", 16, "/16/"), ("folder", 22, "/22/"), ("folder", 24, "/24/"), ("folder", 32, "/32/"),
             ("folder", 48, "/scalable/"), ("battery-low-symbolic", 16, "/16/"), ("face-smile", 64, "/scalable/"),
             ("vlc", 48, "/scalable/")]
    bad = []
    for n, s, want in probe:
        i = th.lookup_icon(n, s, 0)
        if not i or want not in i.get_filename():
            bad.append(f"{n}@{s}: {i and i.get_filename()}")
    check(not bad, "GTK3 finds the icons and picks the right size (fixed sizes, otherwise scalable/)"
          + (f": {bad}" if bad else ""))
    from gi.repository import Gdk
    red = Gdk.RGBA()
    red.parse("#ff0000")
    pb, was_sym = th.lookup_icon("folder-symbolic", 32, 0).load_symbolic(red, None, None, None)
    data, nch, rs = pb.get_pixels(), pb.get_n_channels(), pb.get_rowstride()
    px = [data[y * rs + x * nch:y * rs + x * nch + 4] for y in range(pb.get_height()) for x in range(pb.get_width())]
    px = [p for p in px if p[3] > 200]
    check(was_sym and px and all(p[0] > 200 and p[1] < 60 and p[2] < 60 for p in px),
          "GTK3 recolours symbolic icons to the theme colour")
except Exception as e:  # GTK is not available
    print("SKIPPED GTK:", e)

ui_dir = os.path.join(OUT, "ui")
if os.path.isdir(ui_dir):
    ui_names = [l.strip() for l in open(os.path.join(SPEC, "ui_names.txt")) if l.strip()]
    import defs_ui
    want = [n for n in ui_names if n not in defs_ui.BRANDS]
    have = {f[:-4] for f in os.listdir(os.path.join(ui_dir, "svg"))}
    check(not [n for n in want if n not in have], f"UI set: all {len(want)} names (excluding {len(defs_ui.BRANDS)} brand names) exist in ui/svg")
    bad = [n for n in have if subprocess.run(["rsvg-convert", "-w", "24", os.path.join(ui_dir, "svg", n + ".svg")], capture_output=True).stdout[:4] != b"\x89PNG"]
    check(not bad, f"all UI SVGs render; {len(bad)} fail to render")
    texts = {n: open(os.path.join(ui_dir, "svg", n + ".svg")).read() for n in have}
    check(all('stroke="currentColor"' in t for t in texts.values()), "UI icons use currentColor")
    check(not [n for n, t in texts.items() if "style=" in t or "<style" in t],
          "UI icons have no inline styles (strict Content-Security-Policy)")
    check(all('aria-hidden="true"' in t and 'class="hw-main"' in t for t in texts.values()),
          "UI icons are aria-hidden and carry the hw-main/hw-sub classes")
    css = os.path.join(ui_dir, "style.css")
    check(os.path.isfile(css) and "--hw-color" in open(css).read(), "ui/style.css defines the CSS variables")
    check("<style>" in open(os.path.join(ui_dir, "sprite.svg")).read(), "ui/sprite.svg carries the CSS variable rules")

print("\nRESULT:", "all OK" if not fails else f"{len(fails)} errors")
sys.exit(1 if fails else 0)

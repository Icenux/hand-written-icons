#!/usr/bin/env python3
"""Kontrola hotového motivu: pokrytí specifikace, jedinečnost jmen, vykreslení všech SVG, úplnost variant, GTK.

  .venv/bin/python check.py        (návratový kód 0 = vše v pořádku)
"""
import collections
import os
import subprocess
import sys

import defs_desktop as dd

from paths import OUT, SPEC

T = os.path.join(OUT, "theme", "HandWritten")
fails = []


def check(ok, msg):
    print(("OK   " if ok else "CHYBA"), msg)
    if not ok:
        fails.append(msg)


names = [n for c in dd.CONTEXTS.values() for n in c]
dup = [n for n, c in collections.Counter(names).items() if c > 1]
check(not dup, f"jména jsou jedinečná ({len(names)} ikon)" + (f", duplicity: {dup}" if dup else ""))

spec = [l.strip() for l in open(os.path.join(SPEC, "names.txt")) if l.strip()]
miss = [n for n in spec if n not in set(names)]
check(not miss, f"specifikace freedesktop pokryta ({len(spec) - len(miss)}/{len(spec)})" + (f", chybí: {miss}" if miss else ""))

adw_path = os.path.join(SPEC, "adwaita_missing.txt")
if os.path.isfile(adw_path):
    adw = [l.split()[1] for l in open(adw_path) if l.strip()]
    adw_miss = [n for n in adw if n not in set(names)]
    check(not adw_miss, f"jména navíc používaná GTK/GNOME aplikacemi (z Adwaity) pokryta ({len(adw) - len(adw_miss)}/{len(adw)})"
          + (f", chybí: {adw_miss}" if adw_miss else ""))

missing_files, bad_render, bad_color = [], [], []
for ctx, icons in dd.CONTEXTS.items():
    for n in icons:
        for sub in ("scalable", "16"):
            for suf in ("", "-symbolic"):
                f = os.path.join(T, sub, ctx, n + suf + ".svg")
                if not os.path.isfile(f):
                    missing_files.append(f)
                    continue
                out = subprocess.run(["rsvg-convert", "-w", "24", f], capture_output=True).stdout
                if out[:4] != b"\x89PNG":
                    bad_render.append(f)
                if suf and "#bebebe" not in open(f).read():
                    bad_color.append(f)
check(not missing_files, f"každá ikona má 4 soubory (scalable/16 × barevná/symbolická); chybí {len(missing_files)}")
check(not bad_render, f"všechna SVG se vykreslí; nevykreslitelných {len(bad_render)}")
check(not bad_color, f"symbolické ikony mají barvu #bebebe; chybných {len(bad_color)}")

idx = open(os.path.join(T, "index.theme")).read()
dirs = [d for d in idx.split("Directories=")[1].split("\n")[0].split(",")]
check(all(os.path.isdir(os.path.join(T, d)) for d in dirs) and all(f"[{d}]" in idx for d in dirs),
      f"index.theme: {len(dirs)} adresářů existuje a má sekci")
check("Inherits=hicolor" in idx, "Inherits=hicolor (bez dědění obsahu)")

try:
    import gi
    gi.require_version("Gtk", "3.0")
    from gi.repository import Gtk
    th = Gtk.IconTheme.new()
    th.set_search_path([os.path.join(OUT, "theme")])
    th.set_custom_theme("HandWritten")
    probe = [("folder", 16, "16/"), ("folder", 48, "scalable/"), ("battery-low-symbolic", 16, "16/"),
             ("face-smile", 32, "scalable/"), ("vlc", 48, "scalable/")]
    ok = True
    for n, s, want in probe:
        i = th.lookup_icon(n, s, 0)
        ok &= bool(i) and want in i.get_filename()
    check(ok, "GTK3 najde ikony a volí správnou velikost (16 px → 16/, jinak scalable/)")
except Exception as e:  # GTK není k dispozici
    print("PŘESKOČENO GTK:", e)

ui_dir = os.path.join(OUT, "ui")
if os.path.isdir(ui_dir):
    ui_names = [l.strip() for l in open(os.path.join(SPEC, "ui_names.txt")) if l.strip()]
    import defs_ui
    want = [n for n in ui_names if n not in defs_ui.BRANDS]
    have = {f[:-4] for f in os.listdir(os.path.join(ui_dir, "svg"))}
    check(not [n for n in want if n not in have], f"UI sada: všech {len(want)} jmen (bez {len(defs_ui.BRANDS)} brandových) existuje v ui/svg")
    bad = [n for n in have if subprocess.run(["rsvg-convert", "-w", "24", os.path.join(ui_dir, "svg", n + ".svg")], capture_output=True).stdout[:4] != b"\x89PNG"]
    check(not bad, f"všechna UI SVG se vykreslí; nevykreslitelných {len(bad)}")
    check("currentColor" in open(os.path.join(ui_dir, "svg", "arrow-left.svg")).read(), "UI ikony používají currentColor")

print("\nVÝSLEDEK:", "vše v pořádku" if not fails else f"{len(fails)} chyb")
sys.exit(1 if fails else 0)

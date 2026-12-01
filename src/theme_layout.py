"""Layout of the desktop theme shared by the builders and the checks: fixed sizes, the symbolic SVG format, aliases.

Symbolic icons are filled outlines in #bebebe, written so that both desktops recolour them:
  KDE   replaces the <style id="current-color-scheme"> rules (ColorScheme-Text), the path uses fill="currentColor"
  GTK   overrides the fill of path elements with the theme colour (its symbolic loader injects `fill: … !important`)
Without either of them the icon renders #bebebe.

Aliases: names whose drawing is identical (same paths, also at the hand-simplified small sizes) are written once,
for the first name in CONTEXTS order, the others are relative symlinks to it. The canonical name also gives the seed,
so an icon looks the same under all its names.
"""
import os
import zlib

import defs_16
import defs_desktop as dd

THEME_NAME = "HandWritten"
INHERITS = "Adwaita,breeze,hicolor"  # fallback for names this theme does not have (missing themes are skipped)
SYM_COLOR = "#bebebe"
# fixed sizes: px -> (stroke of the colour variant, stroke of the symbolic variant), both in px
FIXED = {16: (1.15, 1.35), 22: (1.25, 1.45), 24: (1.3, 1.5), 32: (1.5, 1.75)}
DETAIL_MAX = 22  # the hand-simplified drawings from defs_16 are used up to this size
SIZE_DIRS = [str(s) for s in FIXED] + ["scalable"]


def seed_of(name):
    return zlib.crc32(name.encode())


def symbolic_svg(size, d):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
            f'<style type="text/css" id="current-color-scheme">.ColorScheme-Text{{color:{SYM_COLOR}}}</style>'
            f'<path class="ColorScheme-Text" fill="currentColor" fill-rule="evenodd" d="{d}"/></svg>\n')


def _key(name, paths):
    return repr(paths), repr(defs_16.DETAIL16.get(name))


def aliases():
    """{name: (context of the canonical icon, canonical name)} for every name that is an alias."""
    first, out = {}, {}
    for ctx, icons in dd.CONTEXTS.items():
        for name, paths in icons.items():
            k = _key(name, paths)
            if k in first:
                out[name] = first[k]
            else:
                first[k] = (ctx, name)
    return out


def link_target(ctx, target_ctx, target_name, suffix):
    """Relative symlink target from <size>/<ctx>/ to <size>/<target_ctx>/<target_name><suffix>.svg."""
    f = target_name + suffix + ".svg"
    return f if ctx == target_ctx else os.path.join("..", target_ctx, f)


def symlink(target, path):
    if os.path.lexists(path):
        os.remove(path)
    os.symlink(target, path)

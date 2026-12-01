#!/usr/bin/env python3
"""Web output: SVG sprites, single SVGs, favicons, PWA icons, manifest and gallery.

sprite-color.svg     pencil strokes; default colour is the theme green, change it with --hw-color (e.g. currentColor),
                     thickness with --hw-w (see webout.py)
sprite-symbolic.svg  filled outlines in currentColor

  .venv/bin/python build_web.py        -> web/
"""
import io
import json
import os
import re
import shutil
import subprocess
import zlib

from PIL import Image

import defs_desktop as dd
import handicons as h
import theme_layout as tl
import webout

from paths import OUT

SCAL = os.path.join(OUT, "theme", "HandWritten", "scalable")
WEB = os.path.join(OUT, "web")
LOGO = "document-edit"  # icon used as the package logo (favicon, PWA)


def inner(svg):
    s = re.sub(r"<\?xml[^>]*\?>\s*", "", svg)
    m = re.search(r"<svg[^>]*>(.*)</svg>", s, re.S)
    return m.group(1).strip()


def read(path):
    return open(path, encoding="utf-8").read()


def png(svg_text, size):
    return subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size)], input=svg_text.encode(),
                          capture_output=True, check=True).stdout


def main():
    shutil.rmtree(WEB, ignore_errors=True)
    for d in ("svg/color", "svg/symbolic", "icons"):
        os.makedirs(os.path.join(WEB, d))
    index = []
    sym_symbols, col_symbols = [], []
    alias = tl.aliases()
    for ctx, icons in dd.CONTEXTS.items():
        for name in icons:
            col = read(os.path.join(SCAL, ctx, name + ".svg"))
            d = re.search(r' d="([^"]*)"', read(os.path.join(SCAL, ctx, name + "-symbolic.svg"))).group(1)
            sym = (f'<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">'
                   f'<path fill="currentColor" fill-rule="evenodd" d="{d}"/></svg>\n')
            open(os.path.join(WEB, "svg/color", name + ".svg"), "w").write(col)
            open(os.path.join(WEB, "svg/symbolic", name + ".svg"), "w").write(sym)
            if name in alias:  # identical drawing: the symbol only points to the canonical one
                ref = f'<symbol id="{name}" viewBox="0 0 96 96"><use href="#{alias[name][1]}"/></symbol>'
                col_symbols.append(ref)
                sym_symbols.append(ref)
            else:
                col_symbols.append(webout.symbol(name, icons[name], tl.seed_of(name), h.COLOR))
                sym_symbols.append(f'<symbol id="{name}" viewBox="0 0 96 96">{inner(sym)}</symbol>')
            index.append({"name": name, "context": ctx})
    with open(os.path.join(WEB, "sprite-color.svg"), "w") as f:
        f.write(webout.sprite(col_symbols, h.COLOR))
    with open(os.path.join(WEB, "sprite-symbolic.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" aria-hidden="true">\n'
                + "\n".join(sym_symbols) + "\n</svg>\n")
    json.dump(index, open(os.path.join(WEB, "icons.json"), "w"), ensure_ascii=False, indent=1)

    # logo: favicon, PWA
    paint, body = h.svg_parts(dd.CONTEXTS["actions"][LOGO], zlib.crc32(LOGO.encode()))
    logo = f"<g {paint}>{body}</g>"
    fav = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96"><rect width="96" height="96" rx="20" fill="#0a0a0a"/>'
           + logo + "</svg>")
    mask = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96"><rect width="96" height="96" fill="#0a0a0a"/>'
            '<g transform="translate(19.2 19.2) scale(0.6)">' + logo + "</g></svg>")
    open(os.path.join(WEB, "favicon.svg"), "w").write(fav)
    for size, name, src in ((180, "apple-touch-icon.png", fav), (192, "icon-192.png", fav), (512, "icon-512.png", fav),
                            (512, "icon-512-maskable.png", mask)):
        open(os.path.join(WEB, "icons", name), "wb").write(png(src, size))
    ico = [Image.open(io.BytesIO(png(fav, s))).convert("RGBA") for s in (16, 32, 48)]
    ico[2].save(os.path.join(WEB, "favicon.ico"), format="ICO", sizes=[(16, 16), (32, 32), (48, 48)], append_images=ico[:2])
    json.dump({"name": "HandWritten Icons", "short_name": "HandWritten", "start_url": "./", "display": "standalone",
               "background_color": "#0a0a0a", "theme_color": "#0a0a0a",
               "icons": [{"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
                         {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
                         {"src": "icons/icon-512-maskable.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]},
              open(os.path.join(WEB, "site.webmanifest"), "w"), indent=1)

    rows = "\n".join(
        f'<figure data-n="{i["name"]}"><img loading="lazy" src="svg/color/{i["name"]}.svg" alt="" width="48" height="48">'
        f'<svg class="s" width="48" height="48"><use href="sprite-symbolic.svg#{i["name"]}"/></svg>'
        f'<figcaption>{i["name"]}</figcaption></figure>' for i in index)
    open(os.path.join(WEB, "index.html"), "w").write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>HandWritten Icons</title>
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png"><link rel="manifest" href="site.webmanifest">
<meta name="theme-color" content="#0a0a0a">
<style>
:root{{color-scheme:dark;--bg:#0a0a0a;--fg:#d8d8d8;--mut:#808080;--line:#222}}
body{{margin:0;background:var(--bg);color:var(--fg);font:14px/1.4 system-ui,sans-serif}}
header{{position:sticky;top:0;background:var(--bg);padding:12px 16px;border-bottom:1px solid var(--line)}}
h1{{margin:0 0 8px;font-size:18px}}input{{width:100%;max-width:420px;padding:8px 10px;background:#141414;border:1px solid #333;color:inherit;border-radius:6px}}
main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(110px,1fr));gap:8px;padding:16px}}
figure{{margin:0;padding:10px 6px;text-align:center;border:1px solid var(--line);border-radius:8px;cursor:pointer}}
figure:hover{{border-color:#00d966}}img{{vertical-align:middle}}svg.s{{margin-left:6px;color:#bebebe;vertical-align:middle}}
figcaption{{margin-top:6px;font-size:11px;color:var(--mut);word-break:break-all}}
</style></head><body>
<header><h1>HandWritten Icons <small style="color:var(--mut)">{len(index)} icons, colour + symbolic</small></h1>
<input id="q" type="search" placeholder="Search by name…" autofocus></header>
<main id="g">{rows}</main>
<script>
const g=document.getElementById('g'),q=document.getElementById('q');
q.addEventListener('input',()=>{{const v=q.value.trim().toLowerCase();for(const f of g.children)f.hidden=v&&!f.dataset.n.includes(v)}});
g.addEventListener('click',e=>{{const f=e.target.closest('figure');if(f)navigator.clipboard?.writeText(f.dataset.n)}});
</script></body></html>
''')
    print(len(index), "icons -> web/ (sprites, svg, favicon, PWA, index.html)")


if __name__ == "__main__":
    main()

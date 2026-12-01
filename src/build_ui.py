#!/usr/bin/env python3
"""Sestaví sadu UI ikon pro weby a aplikace (jména jako arrow-left, trash-2…) do ui/.

  .venv/bin/python build_ui.py [--sheet X]
ui/svg/<jméno>.svg   tahy v currentColor (barvu řídí CSS `color`, tloušťku proměnná `--hw-w`), viewBox 0 0 96 96
ui/sprite.svg        <symbol id="jméno"> pro <use href="sprite.svg#jméno">
ui/icons.json, ui/index.html (galerie), ui/README.md
"""
import json
import os
import random
import re
import shutil
import sys
import zlib

import cairo

import defs_ui as u
import handicons as h
import svgmin

from paths import OUT as _OUT

OUT = os.path.join(_OUT, "ui")


def svg_for(paths, seed):
    import io
    buf = io.BytesIO()
    surf = cairo.SVGSurface(buf, h.S, h.S)
    ctx = cairo.Context(surf)
    rnd = random.Random(seed)
    for pts in paths:
        h.stroke(ctx, pts, rnd, 4.4, 1.1, 1.0)
        h.stroke(ctx, pts, rnd, 2.2, 1.6, 0.55)
    surf.finish()
    s = svgmin.slim_svg(buf.getvalue().decode())
    s = s.replace("rgb(0%, 85%, 40%)", "currentColor")
    # tloušťku tahu lze měnit v CSS: --hw-w (výchozí 4.4; druhý, tenčí tah je poloviční)
    s = s.replace('stroke-width="4.4"', 'style="stroke-width:calc(var(--hw-w,4.4)*1px)"')
    s = s.replace('stroke-width="2.2"', 'style="stroke-width:calc(var(--hw-w,4.4)*0.5px)"')
    return s.replace('width="96" height="96"', 'width="24" height="24"')


def pascal(name):
    """arrow-left -> ArrowLeft, trash-2 -> Trash2 (PascalCase se nikdy nesrazí s rezervovaným slovem)."""
    return "".join(part[:1].upper() + part[1:] for part in name.split("-"))


def write_js(names):
    """ESM modul s ikonami jako řetězce (tree-shakable) + typy; all.js = mapa jmen na řetězce."""
    exports = {n: pascal(n) for n in names}
    assert len(set(exports.values())) == len(names), "kolize PascalCase jmen"
    lines = ["// HandWritten UI icons – každá ikona je řetězec s inline SVG (kreslí barvou currentColor).",
             "// import { ArrowLeft } from \"hand-written-icons\";"]
    for n, e in exports.items():
        svg = open(os.path.join(OUT, "svg", n + ".svg"), encoding="utf-8").read().strip()
        lines.append(f"export const {e} = {json.dumps(svg)};")
    open(os.path.join(OUT, "index.js"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    open(os.path.join(OUT, "index.d.ts"), "w").write(
        "/** Inline SVG jako řetězec; barvu řídí CSS `color`, tloušťku proměnná `--hw-w`. */\n"
        + "\n".join(f"export const {e}: string;" for e in exports.values()) + "\n")
    imp = "\n".join(f'import {{ {e} }} from "./index.js";' for e in exports.values())
    open(os.path.join(OUT, "all.js"), "w").write(
        imp + "\nexport const icons = {\n" + ",\n".join(f'  "{n}": {e}' for n, e in exports.items())
        + "\n};\nexport const names = Object.keys(icons);\nexport default icons;\n")
    open(os.path.join(OUT, "all.d.ts"), "w").write(
        "export type IconName =\n" + "\n".join(f'  | "{n}"' for n in names) + ";\n"
        "export const icons: Record<IconName, string>;\nexport const names: IconName[];\nexport default icons;\n")


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "svg"))
    index, symbols = [], []
    for name in sorted(u.UI):
        s = svg_for(u.UI[name], zlib.crc32(name.encode()))
        open(os.path.join(OUT, "svg", name + ".svg"), "w").write(s + "\n")
        body = re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1).strip()
        symbols.append(f'<symbol id="{name}" viewBox="0 0 96 96">{body}</symbol>')
        index.append(name)
    open(os.path.join(OUT, "sprite.svg"), "w").write(
        '<svg xmlns="http://www.w3.org/2000/svg" style="display:none">\n' + "\n".join(symbols) + "\n</svg>\n")
    json.dump(index, open(os.path.join(OUT, "icons.json"), "w"), indent=1)
    write_js(index)
    figs = "\n".join(f'<figure data-n="{n}"><svg width="32" height="32"><use href="sprite.svg#{n}"/></svg><figcaption>{n}</figcaption></figure>' for n in index)
    open(os.path.join(OUT, "index.html"), "w").write(f'''<!doctype html>
<html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>HandWritten UI</title>
<style>
:root{{color-scheme:dark;--bg:#0a0a0a;--fg:#00d966;--mut:#808080}}
body{{margin:0;background:var(--bg);color:var(--fg);font:14px system-ui,sans-serif}}
header{{position:sticky;top:0;background:var(--bg);padding:12px 16px;border-bottom:1px solid #222}}
h1{{margin:0 0 8px;font-size:18px;color:#d8d8d8}}input{{width:100%;max-width:420px;padding:8px 10px;background:#141414;border:1px solid #333;color:#d8d8d8;border-radius:6px}}
main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(100px,1fr));gap:8px;padding:16px}}
figure{{margin:0;padding:10px 4px;text-align:center;border:1px solid #222;border-radius:8px;cursor:pointer}}
figure:hover{{border-color:var(--fg)}}svg{{stroke-width:inherit}}figcaption{{margin-top:6px;font-size:11px;color:var(--mut);word-break:break-all}}
</style></head><body>
<header><h1>HandWritten UI <small style="color:var(--mut)">{len(index)} ikon, <code>currentColor</code></small></h1>
<input id="q" type="search" placeholder="Hledat podle jména…" autofocus></header>
<main id="g">{figs}</main>
<script>
const g=document.getElementById('g'),q=document.getElementById('q');
q.addEventListener('input',()=>{{const v=q.value.trim().toLowerCase();for(const f of g.children)f.hidden=v&&!f.dataset.n.includes(v)}});
g.addEventListener('click',e=>{{const f=e.target.closest('figure');if(f)navigator.clipboard?.writeText(f.dataset.n)}});
</script></body></html>
''')
    open(os.path.join(OUT, "README.md"), "w").write(f"""# HandWritten UI

{len(index)} ikon pro weby a aplikace se jmény v běžné UI konvenci (`arrow-left`, `trash-2`, `settings`, `user`, `menu`…).
Brandové ikony (github, twitter, youtube…) záměrně nejsou; seznam jmen je v `spec/ui_names.txt`.

- `svg/<jméno>.svg` – tahy v `currentColor`, `viewBox="0 0 96 96"`; velikost řídí CSS `width`/`height`, barvu `color` a tloušťku tahu proměnná `--hw-w` (výchozí 4.4, např. `style="--hw-w:7"`).
- `sprite.svg` – `<svg width="24" height="24"><use href="sprite.svg#arrow-left"/></svg>`
- `icons.json` – seznam jmen, `index.html` – galerie s vyhledáváním.

Licence: MIT (viz LICENSE-MIT v kořeni repozitáře).
""")
    print(len(index), "UI ikon ->", OUT)
    if "--sheet" in sys.argv:
        names = sorted(u.UI)
        cols, cell = 12, 96 + 18
        rows = (len(names) + cols - 1) // cols
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * cell + 18, rows * (cell + 14) + 18)
        c = cairo.Context(surf)
        c.set_source_rgb(0.07, 0.07, 0.07)
        c.paint()
        c.select_font_face("monospace")
        c.set_font_size(8)
        for i, n in enumerate(names):
            x, y = 18 + (i % cols) * cell, 18 + (i // cols) * (cell + 14)
            c.set_source_surface(h.draw(u.UI[n], zlib.crc32(n.encode())), x, y)
            c.paint()
            c.set_source_rgb(0.5, 0.5, 0.5)
            c.move_to(x, y + 106)
            c.show_text(n[:17])
        surf.write_to_png(sys.argv[sys.argv.index("--sheet") + 1])


if __name__ == "__main__":
    main()

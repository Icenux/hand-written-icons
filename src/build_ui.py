#!/usr/bin/env python3
"""Builds the UI icon set for websites and apps (names like arrow-left, trash-2…) into ui/.

  .venv/bin/python build_ui.py [--sheet X]
ui/svg/<name>.svg   strokes in currentColor, viewBox 0 0 96 96, no inline styles (works with a strict Content-Security-Policy)
ui/style.css        optional: colour, stroke thickness and opacity through CSS variables (--hw-color, --hw-w …)
ui/sprite.svg       <symbol id="name"> for <use href="sprite.svg#name"> (carries the same rules in its own <style>)
ui/esm/<name>.js    one ES module per icon (default export = SVG string, + .d.ts)
ui/icons.json, ui/index.html (gallery), ui/README.md, ui/index.js (re-exports esm/, + index.d.ts, all.js, all.d.ts)
"""
import json
import os
import random
import shutil
import sys
import zlib

import defs_ui as u
import handicons as h
import webout

from paths import OUT as _OUT

OUT = os.path.join(_OUT, "ui")


def svg_for(paths, seed):
    return h.svg_doc(paths, seed, color="currentColor", size=24, classes=True,
                     extra=' class="hw-icon" aria-hidden="true"').strip()


def pascal(name):
    """arrow-left -> ArrowLeft, trash-2 -> Trash2 (PascalCase never collides with a reserved word)."""
    return "".join(part[:1].upper() + part[1:] for part in name.split("-"))


DOC = "/** Inline SVG as a string; colour from CSS `color` (or `--hw-color`), thickness from `--hw-w` (needs style.css). */"


def write_js(names):
    """One ES module per icon (esm/<name>.js, default export = SVG string), index.js re-exports them as named exports
    (tree-shakable), all.js = map of names to strings for dynamic names. Every module has its .d.ts."""
    exports = {n: pascal(n) for n in names}
    assert len(set(exports.values())) == len(names), "PascalCase name collision"
    esm = os.path.join(OUT, "esm")
    os.makedirs(esm, exist_ok=True)
    for n in names:
        svg = open(os.path.join(OUT, "svg", n + ".svg"), encoding="utf-8").read().strip()
        open(os.path.join(esm, n + ".js"), "w", encoding="utf-8").write(f"export default {json.dumps(svg)};\n")
        open(os.path.join(esm, n + ".d.ts"), "w").write(f"{DOC}\ndeclare const icon: string;\nexport default icon;\n")
    open(os.path.join(OUT, "index.js"), "w").write(
        "// HandWritten UI icons – inline SVG strings (currentColor; optional CSS variables: style.css).\n"
        '// import { ArrowLeft } from "hand-written-icons";   or   import ArrowLeft from "hand-written-icons/icons/arrow-left";\n'
        + "\n".join(f'export {{ default as {e} }} from "./esm/{n}.js";' for n, e in exports.items()) + "\n")
    open(os.path.join(OUT, "index.d.ts"), "w").write(
        DOC + "\n" + "\n".join(f"export const {e}: string;" for e in exports.values()) + "\n")
    imp = "\n".join(f'import {e} from "./esm/{n}.js";' for n, e in exports.items())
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
        symbols.append(webout.symbol(name, u.UI[name], zlib.crc32(name.encode())))
        index.append(name)
    open(os.path.join(OUT, "sprite.svg"), "w").write(webout.sprite(symbols))
    open(os.path.join(OUT, "style.css"), "w").write(webout.stylesheet())
    json.dump(index, open(os.path.join(OUT, "icons.json"), "w"), indent=1)
    write_js(index)
    figs = "\n".join(f'<figure data-n="{n}"><svg width="32" height="32" aria-hidden="true"><use href="sprite.svg#{n}"/></svg>'
                     f'<figcaption>{n}</figcaption></figure>' for n in index)
    open(os.path.join(OUT, "index.html"), "w").write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>HandWritten UI</title>
<style>
:root{{color-scheme:dark;--bg:#0a0a0a;--fg:#00d966;--mut:#808080}}
body{{margin:0;background:var(--bg);color:#d8d8d8;font:14px system-ui,sans-serif}}
header{{position:sticky;top:0;background:var(--bg);padding:12px 16px;border-bottom:1px solid #222;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center}}
h1{{margin:0;font-size:18px;flex-basis:100%}}input[type=search]{{flex:1 1 240px;max-width:420px;padding:8px 10px;background:#141414;border:1px solid #333;color:inherit;border-radius:6px}}
label{{display:flex;gap:6px;align-items:center;color:var(--mut);font-size:12px}}
main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(100px,1fr));gap:8px;padding:16px;color:var(--fg)}}
figure{{margin:0;padding:10px 4px;text-align:center;border:1px solid #222;border-radius:8px;cursor:pointer}}
figure:hover{{border-color:var(--fg)}}figcaption{{margin-top:6px;font-size:11px;color:var(--mut);word-break:break-all}}
</style></head><body>
<header><h1>HandWritten UI <small style="color:var(--mut)">{len(index)} icons, <code>currentColor</code></small></h1>
<input id="q" type="search" placeholder="Search by name…" autofocus>
<label>colour <input id="c" type="color" value="#00d966"></label>
<label>thickness <input id="w" type="range" min="2" max="9" step=".2" value="4.4"></label></header>
<main id="g">{figs}</main>
<script>
const g=document.getElementById('g'),q=document.getElementById('q');
q.addEventListener('input',()=>{{const v=q.value.trim().toLowerCase();for(const f of g.children)f.hidden=v&&!f.dataset.n.includes(v)}});
document.getElementById('c').addEventListener('input',e=>g.style.color=e.target.value);
document.getElementById('w').addEventListener('input',e=>g.style.setProperty('--hw-w',e.target.value));
g.addEventListener('click',e=>{{const f=e.target.closest('figure');if(f)navigator.clipboard?.writeText(f.dataset.n)}});
</script></body></html>
''')
    open(os.path.join(OUT, "README.md"), "w").write(f"""# HandWritten UI

{len(index)} icons for websites and apps, named after the common UI convention (`arrow-left`, `trash-2`, `settings`, `user`, `menu`…).
Brand icons (github, twitter, youtube…) are deliberately not included; the list of names is in `src/spec/ui_names.txt`.

- `svg/<name>.svg` – strokes in `currentColor`, `viewBox="0 0 96 96"`, `aria-hidden="true"`, no inline styles
  (works with a strict Content-Security-Policy). Size via CSS `width`/`height`, colour via `color`.
- `style.css` – optional CSS variables: `--hw-color`, `--hw-color-2`, `--hw-w` (thickness, default 4.4), `--hw-sub-opacity`.
- `sprite.svg` – `<svg width="24" height="24"><use href="sprite.svg#arrow-left"/></svg>` (the variables work without `style.css`).
- `esm/<name>.js` – one ES module per icon (`export default` SVG string); `index.js` re-exports them by PascalCase name,
  `all.js` maps names to strings (all with `.d.ts` types).
- `icons.json` – list of names, `index.html` – gallery with search.

License: MIT (see LICENSE-MIT in the repository root).
""")
    print(len(index), "UI icons ->", OUT)
    if "--sheet" in sys.argv:
        import cairo  # previews only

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

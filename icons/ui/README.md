# HandWritten UI

270 icons for websites and apps, named after the common UI convention (`arrow-left`, `trash-2`, `settings`, `user`, `menu`…).
Brand icons (github, twitter, youtube…) are deliberately not included; the list of names is in `src/spec/ui_names.txt`.

- `svg/<name>.svg` – strokes in `currentColor`, `viewBox="0 0 96 96"`; size via CSS `width`/`height`, colour via `color`, stroke thickness via the `--hw-w` variable (default 4.4, e.g. `style="--hw-w:7"`).
- `sprite.svg` – `<svg width="24" height="24"><use href="sprite.svg#arrow-left"/></svg>`
- `index.js`, `all.js` – the icons as inline SVG strings (ES modules, with `.d.ts` types).
- `icons.json` – list of names, `index.html` – gallery with search.

License: MIT (see LICENSE-MIT in the repository root).

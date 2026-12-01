# HandWritten UI

270 icons for websites and apps, named after the common UI convention (`arrow-left`, `trash-2`, `settings`, `user`, `menu`…).
Brand icons (github, twitter, youtube…) are deliberately not included; the list of names is in `src/spec/ui_names.txt`.

- `svg/<name>.svg` – strokes in `currentColor`, `viewBox="0 0 96 96"`, `aria-hidden="true"`, no inline styles
  (works with a strict Content-Security-Policy). Size via CSS `width`/`height`, colour via `color`.
- `style.css` – optional CSS variables: `--hw-color`, `--hw-color-2`, `--hw-w` (thickness, default 4.4), `--hw-sub-opacity`.
- `sprite.svg` – `<svg width="24" height="24"><use href="sprite.svg#arrow-left"/></svg>` (the variables work without `style.css`).
- `esm/<name>.js` – one ES module per icon (`export default` SVG string); `index.js` re-exports them by PascalCase name,
  `all.js` maps names to strings (all with `.d.ts` types).
- `icons.json` – list of names, `index.html` – gallery with search.

License: MIT (see LICENSE-MIT in the repository root).

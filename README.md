# HandWritten

A **hand-drawn style icon set**: 270 UI icons for web apps and a complete desktop icon theme (764 icons).
Wobbly lines, overshoots and double strokes, like sketched with a pencil.

![UI icons](docs/preview-ui.png)

## Get the icons

The finished icons are in [`icons/`](icons/), **no build needed**.

| I want to… | Do this |
|---|---|
| grab a few icons | open `icons/ui/svg/`, click a file, **Download raw file** (or copy the SVG code) |
| get everything | **Code → Download ZIP**, or download the release archive from the Releases page, or `git clone` |
| browse and search | open `icons/ui/index.html` in a browser |

```
icons/
├─ ui/                     270 UI icons for web apps and applications
│  ├─ svg/arrow-left.svg …   one file per icon
│  ├─ sprite.svg             all icons as <symbol>s
│  ├─ style.css              optional: colours and thickness through CSS variables
│  └─ icons.json             list of names
├─ desktop/HandWritten/    freedesktop icon theme: 764 icons, colour + symbolic, scalable + 16/22/24/32 px
└─ web/                    the desktop set as sprites (sprite-color.svg, sprite-symbolic.svg)
```

![Desktop icons](docs/preview-desktop.png)

* UI icon names follow the common web convention (`arrow-left`, `trash-2`, `settings`, `user`, `menu` …). Only the
  *names* are shared with other icon sets, the drawings are original.
* The desktop theme covers every name of the freedesktop [icon naming spec](https://specifications.freedesktop.org/icon-naming-spec/latest/),
  plus the extra names used by GTK/GNOME apps (battery levels, network signal levels, `-rtl` mirrors, emoji categories …).
* **No brand logos.** Icons for GitHub, Twitter, YouTube and similar are deliberately left out. App icons in the desktop
  theme are generic glyphs by function (browser, terminal, game …), not copies of anyone's logo.

## Use on the web

Install the package with Bun or npm (or copy what you need from `icons/ui/` into your project):

```sh
bun add hand-written-icons
npm install hand-written-icons
```

Then import the icons as ready-made inline SVG strings (typed; only the icons you import end up in your bundle):

```ts
import { ArrowLeft, Trash2 } from "hand-written-icons";
import "hand-written-icons/style.css";        // optional: colours and thickness through CSS variables (see below)

button.innerHTML = ArrowLeft;                                    // vanilla
<span dangerouslySetInnerHTML={{ __html: Trash2 }} />            // React
{@html Trash2}                                                   // Svelte
<span v-html="Trash2" />                                         // Vue
```

```ts
import ArrowLeft from "hand-written-icons/icons/arrow-left";                  // one icon = one small module
import icons from "hand-written-icons/all";                                   // icons["arrow-left"] – all 270, for dynamic names
import sprite from "hand-written-icons/sprite.svg";                           // path to the sprite (bundler asset)
import svg from "hand-written-icons/ui/arrow-left.svg" with { type: "text" };   // a single file as text (Bun)
import desktop from "hand-written-icons/web/sprite-color.svg";                // the desktop icon set as a sprite
```

Names are PascalCase of the file name (`arrow-left` → `ArrowLeft`, `trash-2` → `Trash2`).

**Inline SVG**:

```html
<!-- paste the contents of icons/ui/svg/arrow-left.svg, or use the sprite: -->
<svg class="icon"><use href="/icons/sprite.svg#arrow-left"/></svg>
```

### Colours and thickness

The icons draw with `currentColor`, so by default they simply take the text colour of the element around them. To match
your design, set CSS variables on the icon or on any parent (`:root` for the whole site):

```css
@import "hand-written-icons/style.css";   /* or <link rel="stylesheet" href="…/icons/ui/style.css"> */

:root {
  --hw-color: #4f46e5;       /* stroke colour            (default: currentColor) */
  --hw-color-2: #a5b4fc;     /* the second, thin stroke  (default: --hw-color)   */
  --hw-w: 5;                 /* thickness on the 96 grid (default: 4.4)          */
  --hw-sub-opacity: .4;      /* opacity of the thin stroke (default: .55)        */
}
.icon { width: 24px; height: 24px; }
.danger .icon { --hw-color: #dc2626; }
```

`style.css` is needed only for inline icons (SVG files, the strings from the package). The sprite carries the same rules
inside, so the variables work with `<use href="sprite.svg#…">` on their own. The icons contain no inline `style`
attributes, so they also work on sites with a strict Content-Security-Policy (`style-src 'self'`). Every icon has
`aria-hidden="true"`; add a text label (`aria-label` on the button) where the icon carries meaning.

The desktop set as web sprites (`icons/web/`): `sprite-color.svg` keeps the theme green by default and takes the same
variables (`--hw-color: currentColor` makes it follow the text colour); `sprite-symbolic.svg` is filled in `currentColor`.

**With a bundler** (Vite, webpack …) import single files through an SVG plugin such as SVGR / `vite-svg-loader`:

```js
import ArrowLeft from "./icons/ui/svg/arrow-left.svg?react";   // vite-plugin-svgr
```

Things to know:

* In an `<img src>` neither `color` nor the variables can reach the icon, so it renders black. Use inline `<svg>` / `<use>`
  instead.
* `<use href="sprite.svg#…">` pointing to another origin is blocked by browsers. Serve the sprite from your own domain,
  or inline the SVGs.
* `icons/ui/sprite.svg` is about 0.6 MB (about 170 KB gzipped) for all 270 icons; a single icon is around 2.3 KB. Import
  single icons or copy only the ones you use if size matters.

## Use on the desktop

Copy `icons/desktop/HandWritten` to `~/.local/share/icons/` with `cp -a` (it keeps the symlinks; or run `make user-install`,
`sudo make install` for the whole system), then pick **HandWritten** in your appearance settings, or:

```sh
gsettings set org.gnome.desktop.interface icon-theme HandWritten
```

On KDE Plasma pick it in *System Settings → Colors & Themes → Icons*. Qt applications elsewhere use the GTK icon theme
when started with `QT_QPA_PLATFORMTHEME=gtk3`. On Arch Linux you can also build a package: `cd packaging/arch && makepkg -si`.

* **Sizes:** fixed 16, 22, 24 and 32 px drawn on the pixel grid (sharp in panels, toolbars and menus), scalable SVG for
  everything else.
* **Symbolic icons** (`*-symbolic.svg`) follow the colour of the desktop theme on GNOME/GTK and on KDE Plasma
  (`ColorScheme-Text` stylesheet).
* **Missing names** fall back to Adwaita, then Breeze, then hicolor (`Inherits=Adwaita,breeze,hicolor`; themes that are
  not installed are skipped), so an app never shows an empty icon, at worst one in a different style.
* Names with an identical drawing (aliases such as `preferences-desktop-keyboard` → `input-keyboard`) are symlinks.

## Build from source

You only need this to change or extend the icons. Needs Python 3, `python-cairo` (system package), `librsvg`
(`rsvg-convert`) and `gtk-update-icon-cache`.

```sh
make            # build everything into build/ and run the checks
make icons      # public build -> icons/   (this is what gets committed; CI fails if icons/ differs from src/)
make dist       # release archive in dist/
make check      # naming-spec coverage, every SVG renders, GTK lookup works
```

The icons are defined as code in `src/` and rendered with a fixed random seed, so the output is reproducible.

### Releasing

1. Bump the version in `package.json`, `Makefile` (`VERSION`) and `packaging/arch/PKGBUILD`, run `make icons` and `npm test`.
2. Merge, then tag the merge commit: `git tag v1.2.3 && git push origin v1.2.3`.
3. The workflow `.github/workflows/publish.yml` publishes the package to npm (Trusted Publishing, with provenance).
   For the very first publish, before a trusted publisher can be set up on npmjs.com, it uses the repository secret
   `NPM_TOKEN`; afterwards configure the trusted publisher (workflow `publish.yml`) and delete the secret.

### Dependency updates

Dependabot (`.github/dependabot.yml`) checks every Monday for new versions of the GitHub Actions in the workflows and of
the Python packages in `requirements.txt`, and opens one grouped pull request per kind. The CI runs on it as on any
pull request. A new shapely can move the generated outlines by a fraction of a pixel; the CI then fails with
"icons/ differs from what src/ generates". In that case:

```sh
git fetch origin && git switch <dependabot branch>
rm -rf .venv && make icons      # fresh venv with the new version
git add icons && git commit -m "Regenerate icons for the new shapely" && git push
```

## Repository layout

| Path | Purpose |
|---|---|
| `icons/` | the finished icons (what you download) |
| `src/` | the generator: `handicons.py` (pencil-stroke renderer), `defs_*.py` (icon definitions; `defs_desktop.py` loads them all), `build_theme.py` + `build_fixed.py` (desktop theme), `build_ui.py`, `build_web.py`, `webout.py` (shared web output), `theme_layout.py` (sizes, symbolic format, aliases), `check.py`, `test_package.mjs` (npm package test) |
| `src/spec/` | lists of icon *names* used for coverage checks |
| `docs/` | README previews (`make docs`) |
| `screenshots/` | images used in pull requests |
| `packaging/arch/` | PKGBUILD |
| `.github/` | `workflows/ci.yml` (build, checks, `icons/` matches `src/`, npm test on every PR), `workflows/publish.yml` (npm release on `v*` tags), `dependabot.yml` (weekly dependency updates) |

## Known limitations

* The colour variant is a single green. Symbolic icons are recoloured by the desktop theme.
* Icons are drawn on a 96×96 grid. At 16 px the hand-drawn wobble is barely visible, and a few dense icons (badges,
  keyboards) are simplified by hand.
* Desktop app icons of the same kind (all games, all mixers …) look identical on purpose (they are symlinks).
* Sizes other than 16/22/24/32 px come from the scalable SVGs.
* On Windows a plain copy of the repository turns the alias symlinks into small text files; use the theme on Linux.

## License

MIT (see `LICENSE-MIT`).

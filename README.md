# HandWritten Icons

[![CI](https://github.com/Icenux/hand-written-icons/actions/workflows/ci.yml/badge.svg)](https://github.com/Icenux/hand-written-icons/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE-MIT)

A **hand-drawn style icon set**: 270 UI icons for web apps and a complete desktop icon theme (764 icons).
Wobbly lines, overshoots and double strokes, like sketched with a pencil.

* **For the web:** an npm package for Bun and npm with typed, tree-shakable SVG strings, single SVG files and sprites.
  Colour, stroke thickness and opacity follow your design through CSS variables, and the icons work with a strict
  Content-Security-Policy.
* **For the desktop:** a freedesktop icon theme for GNOME, KDE Plasma and other Linux desktops, with colour and
  symbolic variants, sharp fixed sizes (16, 22, 24, 32 px) and scalable SVG.
* **Generated from code** with a fixed seed: every icon is reproducible, and the CI checks that the published files match
  the source.

![UI icons](docs/preview-ui.png)

## Get the icons

The finished icons are in [`icons/`](icons/), **no build needed**.

| I want to… | Do this |
|---|---|
| grab a few icons | open `icons/ui/svg/`, click a file, **Download raw file** (or copy the SVG code) |
| get everything | **Code → Download ZIP** or `git clone` |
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

## Where it works

"Web and Linux" is what the set is made and tested for. The files are plain SVG, so they are useful elsewhere too:

| Where | UI icons (270) | Desktop theme (764) |
|---|---|---|
| websites, on any system and browser | npm package, SVG files, sprite | sprites in `icons/web/` |
| Electron, Tauri and other web-based apps | same as on the web | same as on the web |
| Linux desktop (GNOME, KDE Plasma …) | SVG files | **installs as an icon theme** |
| Figma, Inkscape, Illustrator, documents | import the SVG files | import the SVG files |
| Android, iOS | convert the SVG files (Vector Drawable, Xcode asset) | convert the SVG files |
| Windows, macOS | SVG files in your own app | single files only, not installable as a theme |

* The CSS variables work only on the web. Elsewhere change the colour in the program or in the file.
* The conversion for Android and iOS is not part of this repository and is not tested here.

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

### Install as a package (Debian, Ubuntu, Arch)

The theme is in the shared [Icenux package repository](https://github.com/Icenux/icenux), signed, so updates arrive with
the normal system update. The package is called `hand-written-icon-theme`.

Debian / Ubuntu / Mint:

```sh
sudo curl -fsSL https://icenux.github.io/icenux/icenux.asc -o /usr/share/keyrings/icenux.asc
echo 'deb [signed-by=/usr/share/keyrings/icenux.asc] https://icenux.github.io/icenux/apt ./' \
  | sudo tee /etc/apt/sources.list.d/icenux.list
sudo apt update && sudo apt install hand-written-icon-theme
```

Arch Linux (add the signed Icenux repository once; the [Icenux README](https://github.com/Icenux/icenux#how-to-use-it)
has the key fingerprint to check):

```sh
sudo curl -fsSLo /tmp/icenux.asc https://icenux.github.io/icenux/icenux.asc
sudo pacman-key --add /tmp/icenux.asc
sudo pacman-key --lsign-key DED12904B5BAE37D0661C626A72C50E3F90CD644
printf '[icenux]\nSigLevel = Required\nServer = https://icenux.github.io/icenux/arch/$arch\n' | sudo tee -a /etc/pacman.conf
sudo pacman -Sy hand-written-icon-theme
```

Then pick **HandWritten** in your appearance settings (see below). Installing the `.deb` also adds the Icenux source
for later updates.

### Install from the repository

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

You only need this to change or extend the icons. The build creates its own virtual environment (`.venv`, packages from
`requirements.txt`, verified by hash) and needs these system packages:

| | Debian / Ubuntu | Arch Linux |
|---|---|---|
| Python 3.12+ with venv | `python3-venv` | `python` |
| rendering checks, favicons (`rsvg-convert` + SVG loader for GTK) | `librsvg2-bin librsvg2-common` | `librsvg` |
| icon cache | `libgtk-3-bin` | `gtk-update-icon-cache` |
| GTK checks (optional, skipped when missing) | `python3-gi gir1.2-gtk-3.0` | `python-gobject gtk3` |
| PNG previews `make docs` (optional) | `python3-cairo` | `python-cairo` |

```sh
make            # build everything into build/ and run the checks
make icons      # public build -> icons/   (this is what gets committed; CI fails if icons/ differs from src/)
make dist       # release archive in dist/
make check      # naming-spec coverage, every SVG renders, GTK lookup works
make docs       # README previews in docs/
npm test        # the npm package resolves every export (Node 22+)
```

The icons are defined as code in `src/` and rendered with a fixed random seed, so the output is reproducible.

### Releasing

1. Bump the version in `package.json`, `Makefile` (`VERSION`) and `packaging/arch/PKGBUILD`, move the *Unreleased*
   entries in `CHANGELOG.md` under the new version, run `make icons` and `npm test`.
2. Merge, then tag the merge commit: `git tag v1.2.3 && git push origin v1.2.3`.
3. The workflow `.github/workflows/publish.yml` publishes the package to npm (Trusted Publishing, with provenance).
   Version 1.2.0 was published by hand, because the package did not exist yet. Before the next release configure the
   trusted publisher on npmjs.com (package → Settings → Trusted Publisher → GitHub Actions: organization `Icenux`,
   repository `hand-written-icons`, workflow `publish.yml`) and remove the unused `NODE_AUTH_TOKEN` line from the
   workflow; otherwise the workflow needs the repository secret `NPM_TOKEN`.
4. The workflow `.github/workflows/release.yml` builds the `.deb` and the Arch package with
   [nfpm](https://nfpm.goreleaser.com) (`packaging/package.sh`), tests the installation on Ubuntu, Debian and Arch and
   creates the GitHub release. The signing key never reaches GitHub: the maintainer then signs the checksums on their own
   computer and uploads the packages with
   `icenux-app-sign-upload.sh Icenux/hand-written-icons hand-written-icon-theme v1.2.3`.
5. The shared [Icenux repository](https://github.com/Icenux/icenux) picks the signed packages up from the release
   (it checks the signature of `SHA256SUMS` against `keys/hand-written-icon-theme.asc` there) within the hour.

### Dependency updates

Dependabot (`.github/dependabot.yml`) checks every Monday for new versions of the GitHub Actions in the workflows and of
the Python packages, and opens one grouped pull request per kind. The CI runs on it as on any
pull request. A new shapely can move the generated outlines by a fraction of a pixel; the CI then fails with
"icons/ differs from what src/ generates". In that case:

```sh
git fetch origin && git switch <dependabot branch>
rm -rf .venv && make icons      # fresh venv with the new version
git add icons && git commit -m "Regenerate icons for the new shapely" && git push
```

`requirements.txt` is generated from `requirements.in` and pins every package with its hashes. After a manual change of
`requirements.in` regenerate it with Python 3.12: `pip-compile --generate-hashes --strip-extras requirements.in`.

### Contributing

`main` is protected: changes go through a pull request, the CI check `icons` must pass and the branch must be up to date
with `main`. Merge with **Squash and merge** or **Rebase and merge** (the history is linear and commits on `main` are
signed). Tags (releases are `v*`) cannot be moved or deleted.

1. Branch off the current `main`, change the definitions in `src/`.
2. `make icons` and commit the regenerated `icons/` together with the source.
3. Optional: `pre-commit install` runs the linters (ruff, Biome) and a secret scan before each commit.
4. Open a pull request; the CI builds everything again and compares it with your `icons/`.

## Repository layout

| Path | Purpose |
|---|---|
| `icons/` | the finished icons (what you download) |
| `src/` | the generator: `handicons.py` (pencil-stroke renderer), `defs_*.py` (icon definitions; `defs_desktop.py` loads them all), `build_theme.py` + `build_fixed.py` (desktop theme), `build_ui.py`, `build_web.py`, `webout.py` (shared web output), `png.py` (PNG helpers), `theme_layout.py` (sizes, symbolic format, aliases), `check.py`, `test_package.mjs` (npm package test) |
| `src/spec/` | lists of icon *names* used for coverage checks |
| `docs/` | README previews (`make docs`) |
| `screenshots/` | images used in pull requests |
| `packaging/` | `nfpm.yaml`, `package.sh` and `files/` (`.deb` and Arch package for the Icenux repository), `arch/` (PKGBUILD for building from source) |
| `.github/` | `workflows/ci.yml` (build, checks, `icons/` matches `src/`, npm test on every PR), `workflows/publish.yml` (npm release on `v*` tags), `workflows/release.yml` (packages and GitHub release on `v*` tags), `dependabot.yml` (weekly dependency updates) |

## Known limitations

* The colour variant of the desktop theme is a single green; symbolic icons are recoloured by the desktop theme. On the
  web every colour is up to you (CSS variables).
* Icons are drawn on a 96×96 grid. At 16 px the hand-drawn wobble is barely visible, and a few dense icons (badges,
  keyboards) are simplified by hand.
* Desktop app icons of the same kind (all games, all mixers …) look identical on purpose (they are symlinks).
* Sizes other than 16/22/24/32 px come from the scalable SVGs.
* On Windows a plain copy of the repository turns the alias symlinks into small text files; use the theme on Linux.

## License

MIT (see `LICENSE-MIT`).

# HandWritten

🇬🇧 [English README](README.md) · 🇨🇿 česky (tento soubor)

**Ručně psané ikony**: 270 UI ikon pro webové aplikace a kompletní desktopový motiv ikon (765 ikon).
Rozklepané čáry, přesahy a dvojité tahy, jako načrtnuté tužkou.

![UI ikony](docs/preview-ui.png)

## Stažení ikon

Hotové ikony jsou ve složce [`icons/`](icons/), **není potřeba nic sestavovat**.

| Chci… | Postup |
|---|---|
| pár ikon | otevřít `icons/ui/svg/`, kliknout na soubor, **Download raw file** (nebo zkopírovat kód SVG) |
| všechno | **Code → Download ZIP**, nebo archiv vydání ze stránky Releases, nebo `git clone` |
| procházet a hledat | otevřít `icons/ui/index.html` v prohlížeči |

```
icons/
├─ ui/                     270 UI ikon pro webové aplikace a programy
│  ├─ svg/arrow-left.svg …   jeden soubor na ikonu
│  ├─ sprite.svg             všechny ikony jako <symbol>
│  └─ icons.json             seznam jmen
├─ desktop/HandWritten/    freedesktop motiv ikon: 765 ikon, barevné + symbolické, scalable + 16 px
└─ web/                    desktopová sada jako sprity (sprite-color.svg, sprite-symbolic.svg)
```

![Desktopové ikony](docs/preview-desktop.png)

* Jména UI ikon odpovídají běžné webové konvenci (`arrow-left`, `trash-2`, `settings`, `user`, `menu` …). S jinými sadami
  se shodují jen **jména**, kresby jsou původní.
* Desktopový motiv pokrývá všechna jména z freedesktop [icon naming spec](https://specifications.freedesktop.org/icon-naming-spec/latest/)
  a navíc jména, která používají GTK/GNOME aplikace (úrovně baterie, signál sítě, zrcadla `-rtl`, emoji kategorie …).
* **Žádná loga značek.** Ikony pro GitHub, Twitter, YouTube a podobné záměrně nejsou. Ikony aplikací v desktopovém motivu
  jsou obecné glyfy podle funkce (prohlížeč, terminál, hra …), ne kopie cizích log.

## Použití na webu

Zkopíruj z `icons/ui/` do projektu, co potřebuješ, **nebo to nainstaluj jako balíček** (funguje s Bunem, npm, pnpm):

```sh
bun add github:Icenux/hand-written-icons        # přímo z GitHubu (celý repozitář, ~15 MB, bez registru)
bun add <URL souboru hand-written-icons-1.0.0.tgz ze stránky Releases>   # štíhle: jen ikony, ~0,7 MB
```

Pak je importuj jako hotové inline SVG řetězce (tree-shakable, s typy; do bundlu se dostanou jen ty, které importuješ):

```ts
import { ArrowLeft, Trash2 } from "hand-written-icons";

button.innerHTML = ArrowLeft;                                    // čisté JS
<span dangerouslySetInnerHTML={{ __html: Trash2 }} />            // React
{@html Trash2}                                                   // Svelte
<span v-html="Trash2" />                                         // Vue
```

```ts
import svg from "hand-written-icons/ui/arrow-left.svg" with { type: "text" };   // jeden soubor jako text
import icons from "hand-written-icons/all";                                   // icons["arrow-left"] – všech 270, pro dynamická jména
import sprite from "hand-written-icons/sprite.svg";                           // cesta ke sprite (asset bundleru)
```

Jména jsou PascalCase z názvu souboru (`arrow-left` → `ArrowLeft`, `trash-2` → `Trash2`).

**Inline SVG** (barvu a tloušťku řídí CSS):

```html
<!-- vlož obsah icons/ui/svg/arrow-left.svg, nebo použij sprite: -->
<svg class="icon"><use href="/icons/sprite.svg#arrow-left"/></svg>
```

```css
.icon { width: 24px; height: 24px; color: #0a7; }   /* velikost a barva */
.icon.bold { --hw-w: 7; }                            /* tloušťka tahu, výchozí 4,4 */
```

Je třeba vědět:

* Ikony kreslí barvou `currentColor`, berou tedy CSS `color` prvku. V `<img src>` se barva nedědí a ikona je černá.
  Použij inline `<svg>` / `<use>`.
* `<use href="sprite.svg#…">` odkazující na jinou doménu prohlížeče blokují. Sprite servíruj z vlastní domény, nebo SVG vkládej inline.
* `icons/ui/sprite.svg` má asi 0,9 MB (asi 210 KB po gzipu) za všech 270 ikon, jedna ikona asi 3,5 KB. Když záleží na
  velikosti, kopíruj jen ikony, které používáš.

## Použití na desktopu

Zkopíruj `icons/desktop/HandWritten` do `~/.local/share/icons/` (nebo `make user-install`, pro celý systém `sudo make install`)
a vyber motiv **HandWritten** v nastavení vzhledu, nebo:

```sh
gsettings set org.gnome.desktop.interface icon-theme HandWritten
```

Qt aplikace berou GTK ikonový motiv, když se spustí s `QT_QPA_PLATFORMTHEME=gtk3`. Na Archu lze sestavit i balíček:
`cd packaging/arch && makepkg -si`.

## Sestavení ze zdrojů

Potřeba jen když chceš ikony měnit nebo rozšiřovat. Vyžaduje Python 3, `python-cairo` (systémový balíček), `librsvg`
(`rsvg-convert`) a `gtk-update-icon-cache`.

```sh
make            # sestaví vše do build/ a spustí kontroly
make icons      # veřejné sestavení -> icons/   (to se commituje)
make dist       # archiv vydání v dist/
make check      # pokrytí specifikací, vykreslení všech SVG, GTK
```

Ikony jsou definované jako kód v `src/` a vykreslují se s pevným seedem, takže výstup je opakovatelný.

## Struktura repozitáře

| Cesta | Účel |
|---|---|
| `icons/` | hotové ikony (to se stahuje) |
| `src/` | generátor: `handicons.py` (kreslení tahů), `defs_*.py` (definice ikon), `build_*.py`, `check.py` |
| `src/spec/` | seznamy **jmen** ikon pro kontrolu pokrytí |
| `docs/` | náhledy do README |
| `packaging/arch/` | PKGBUILD |

## Známá omezení

* Barevná varianta je jednobarevná zelená. Symbolické ikony se přebarvují podle motivu.
* Ikony jsou kreslené na mřížce 96×96. Při 16 px rozklepání skoro zmizí a několik hustých ikon (odznáčky, klávesnice)
  je zjednodušeno ručně.
* Ikony aplikací stejného druhu (všechny hry, všechny mixy …) jsou záměrně stejné.
* Ručně laděná pevná velikost je jen 16 px, ostatní velikosti se berou ze scalable SVG.

## Licence

MIT (`LICENSE-MIT`).

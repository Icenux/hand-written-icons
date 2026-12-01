# HandWritten UI

270 ikon pro weby a aplikace se jmény v běžné UI konvenci (`arrow-left`, `trash-2`, `settings`, `user`, `menu`…).
Brandové ikony (github, twitter, youtube…) záměrně nejsou; seznam jmen je v `spec/ui_names.txt`.

- `svg/<jméno>.svg` – tahy v `currentColor`, `viewBox="0 0 96 96"`; velikost řídí CSS `width`/`height`, barvu `color` a tloušťku tahu proměnná `--hw-w` (výchozí 4.4, např. `style="--hw-w:7"`).
- `sprite.svg` – `<svg width="24" height="24"><use href="sprite.svg#arrow-left"/></svg>`
- `icons.json` – seznam jmen, `index.html` – galerie s vyhledáváním.

Licence: MIT (viz LICENSE-MIT v kořeni repozitáře).

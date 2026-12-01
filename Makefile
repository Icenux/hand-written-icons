# HandWritten – generátor a instalace ikon
#   make            místní sestavení do build/ (včetně případných soukromých ikon) + kontrola
#   make icons      VEŘEJNÉ sestavení (bez soukromého modulu) → icons/ (to se commituje a stahuje)
#   make dist       archiv vydání dist/hand-written-icons-<verze>.tar.gz z icons/
PREFIX ?= /usr
DESTDIR ?=
VERSION := 1.0.0
SRC := src
PY := $(CURDIR)/.venv/bin/python
BUILD := $(CURDIR)/build
PUB := $(CURDIR)/.icons-build
# motiv, který se instaluje; výchozí je veřejný z repozitáře, místní verzi: make user-install THEME=build/theme/HandWritten
THEME ?= icons/desktop/HandWritten

.PHONY: all venv build web ui check icons pack dist docs install user-install uninstall clean

all: build web ui check

venv:
	@test -x $(PY) || (python3 -m venv --system-site-packages .venv && .venv/bin/pip install -q -r requirements.txt)

build: venv
	cd $(SRC) && HW_OUT=$(BUILD) $(PY) build_theme.py
	gtk-update-icon-cache -f -t $(BUILD)/theme/HandWritten

web: venv
	cd $(SRC) && HW_OUT=$(BUILD) $(PY) build_web.py

ui: venv
	cd $(SRC) && HW_OUT=$(BUILD) $(PY) build_ui.py

docs: venv
	cd $(SRC) && $(PY) make_docs.py

check: venv
	cd $(SRC) && HW_OUT=$(BUILD) $(PY) check.py

# veřejné sestavení do icons/ (bez soukromých ikon, HW_PUBLIC=1); výsledek se commituje
icons: venv
	rm -rf $(PUB)
	cd $(SRC) && HW_PUBLIC=1 HW_OUT=$(PUB) $(PY) build_theme.py && HW_PUBLIC=1 HW_OUT=$(PUB) $(PY) build_ui.py \
	  && HW_PUBLIC=1 HW_OUT=$(PUB) $(PY) build_web.py && HW_PUBLIC=1 HW_OUT=$(PUB) $(PY) check.py
	rm -rf icons && mkdir -p icons/ui icons/desktop icons/web
	cp -r $(PUB)/ui/svg $(PUB)/ui/sprite.svg $(PUB)/ui/icons.json $(PUB)/ui/index.html $(PUB)/ui/README.md \
	   $(PUB)/ui/index.js $(PUB)/ui/index.d.ts $(PUB)/ui/all.js $(PUB)/ui/all.d.ts icons/ui/
	cp -r $(PUB)/theme/HandWritten icons/desktop/ && rm -f icons/desktop/HandWritten/icon-theme.cache
	cp $(PUB)/web/sprite-symbolic.svg $(PUB)/web/sprite-color.svg $(PUB)/web/icons.json icons/web/
	rm -rf $(PUB)
	@echo "-> icons/ ($$(find icons -type f | wc -l) souborů)"

dist: icons
	rm -rf dist && mkdir dist
	tar czf dist/hand-written-icons-$(VERSION).tar.gz icons docs LICENSE-MIT README.md README.cs.md
	@echo "-> dist/hand-written-icons-$(VERSION).tar.gz"

# štíhlý balíček pro Bun/npm (jen icons/ui, README, licence) → dist/hand-written-icons-<verze>.tgz; vyžaduje hotové icons/
pack:
	@test -d icons/ui || (echo "nejdřív make icons"; exit 1)
	mkdir -p dist && bun pm pack --destination dist

# instalace motivu (DESTDIR/PREFIX jako u balíčků); cache se vytvoří až po instalaci
install:
	install -d $(DESTDIR)$(PREFIX)/share/icons/HandWritten $(DESTDIR)$(PREFIX)/share/licenses/hand-written-icon-theme
	cp -r $(THEME)/16 $(THEME)/scalable $(THEME)/index.theme $(DESTDIR)$(PREFIX)/share/icons/HandWritten/
	install -m644 LICENSE-MIT $(DESTDIR)$(PREFIX)/share/licenses/hand-written-icon-theme/
	-gtk-update-icon-cache -f -t $(DESTDIR)$(PREFIX)/share/icons/HandWritten

user-install:
	$(MAKE) install PREFIX=$(HOME)/.local THEME=$(THEME)

uninstall:
	rm -rf $(DESTDIR)$(PREFIX)/share/icons/HandWritten $(DESTDIR)$(PREFIX)/share/licenses/hand-written-icon-theme

clean:
	rm -rf build .icons-build dist preview/*.png src/__pycache__

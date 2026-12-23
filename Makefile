# HandWritten – icon generator and installer
#   make            local build into build/ (including any private icons) + checks
#   make icons      PUBLIC build (without the private module) -> icons/ (this is what gets committed and downloaded)
#   make pack       slim package for Bun/npm -> dist/hand-written-icons-<version>.tgz
#   make dist       release archive dist/hand-written-icons-<version>.tar.gz from icons/
PREFIX ?= /usr
DESTDIR ?=
VERSION := 1.2.1
SRC := src
PY := $(CURDIR)/.venv/bin/python
BUILD := $(CURDIR)/build
PUB := $(CURDIR)/.icons-build
# theme to install; the default is the public one from the repository, for a local build: make user-install THEME=build/theme/HandWritten
THEME ?= icons/desktop/HandWritten

.PHONY: all venv build web ui check icons pack dist docs install user-install uninstall clean

all: build web ui check

venv:
	@test -x $(PY) || (python3 -m venv --system-site-packages .venv && .venv/bin/pip install -q --require-hashes -r requirements.txt)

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

# public build into icons/ (without private icons, HW_PUBLIC=1); the result is what gets committed
icons: venv
	rm -rf $(PUB)
	cd $(SRC) && HW_PUBLIC=1 HW_OUT=$(PUB) $(PY) build_theme.py && HW_PUBLIC=1 HW_OUT=$(PUB) $(PY) build_ui.py \
	  && HW_PUBLIC=1 HW_OUT=$(PUB) $(PY) build_web.py && HW_PUBLIC=1 HW_OUT=$(PUB) $(PY) check.py
	rm -rf icons && mkdir -p icons/ui icons/desktop icons/web
	cp -r $(PUB)/ui/svg $(PUB)/ui/esm $(PUB)/ui/sprite.svg $(PUB)/ui/style.css $(PUB)/ui/icons.json $(PUB)/ui/index.html $(PUB)/ui/README.md \
	   $(PUB)/ui/index.js $(PUB)/ui/index.d.ts $(PUB)/ui/all.js $(PUB)/ui/all.d.ts icons/ui/
	cp -a $(PUB)/theme/HandWritten icons/desktop/ && rm -f icons/desktop/HandWritten/icon-theme.cache
	cp $(PUB)/web/sprite-symbolic.svg $(PUB)/web/sprite-color.svg $(PUB)/web/icons.json icons/web/
	rm -rf $(PUB)
	@echo "-> icons/ ($$(find icons -type f | wc -l) files)"

dist: icons
	rm -rf dist && mkdir dist
	tar czf dist/hand-written-icons-$(VERSION).tar.gz icons docs LICENSE-MIT README.md
	@echo "-> dist/hand-written-icons-$(VERSION).tar.gz"

# slim package for Bun/npm (only icons/ui, README, license) -> dist/hand-written-icons-<version>.tgz; needs a finished icons/
pack:
	@test -d icons/ui || (echo "run make icons first"; exit 1)
	mkdir -p dist && bun pm pack --destination dist

# install the theme (DESTDIR/PREFIX as usual for packages); the icon cache is created after installation
install:
	install -d $(DESTDIR)$(PREFIX)/share/icons/HandWritten $(DESTDIR)$(PREFIX)/share/licenses/hand-written-icon-theme
	cp -a $(THEME)/. $(DESTDIR)$(PREFIX)/share/icons/HandWritten/ && rm -f $(DESTDIR)$(PREFIX)/share/icons/HandWritten/icon-theme.cache
	install -m644 LICENSE-MIT $(DESTDIR)$(PREFIX)/share/licenses/hand-written-icon-theme/
	-gtk-update-icon-cache -f -t $(DESTDIR)$(PREFIX)/share/icons/HandWritten

user-install:
	$(MAKE) install PREFIX=$(HOME)/.local THEME=$(THEME)

uninstall:
	rm -rf $(DESTDIR)$(PREFIX)/share/icons/HandWritten $(DESTDIR)$(PREFIX)/share/licenses/hand-written-icon-theme

clean:
	rm -rf build .icons-build dist preview/*.png src/__pycache__

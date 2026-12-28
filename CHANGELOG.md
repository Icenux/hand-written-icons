# Changelog

All notable changes to HandWritten Icons are listed here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [1.2.2] - 2026-12-28

The icons are the same as in 1.2.1; this release fixes the metadata of the Arch package.

### Fixed

- Arch package: the directories of the theme are recorded with the correct mode (`755`), so
  `pacman -Qkk` no longer reports a "Permissions mismatch" for each of them. The files on disk were
  always correct; only the package metadata was wrong.

## [1.2.1] - 2026-12-23

The icons are the same as in 1.2.0; this release brings the documentation and the build up to date.

### Added

- README: where the icons can be used besides the web and the Linux desktop.

### Changed

- The README title is "HandWritten Icons"; the desktop theme is still called `HandWritten`.
- Building from source needs Python 3.12 or newer, and the Python packages are installed with verified hashes.

### Removed

- Pillow is no longer needed to build the icons.

## [1.2.0] - 2026-12-01

First tagged release.

### Added

- `.deb` and Arch Linux packages of the desktop theme for the Icenux repository.
- One ES module per icon (`hand-written-icons/icons/<name>`) and exports for the desktop web sprites.
- Optional `style.css` with CSS variables for colour, stroke thickness and opacity.
- Fixed desktop sizes 22, 24 and 32 px next to 16 px, drawn on the pixel grid.

### Changed

- UI icons have no inline styles, so they work with a strict Content-Security-Policy.
- SVG files, sprites and JS strings are about 25 % smaller; shapes differ by fractions of a pixel.
- Symbolic icons follow the KDE Plasma colour scheme as well.
- Desktop icons with an identical drawing are symlinks, and missing names fall back to Adwaita, Breeze and hicolor.

[Unreleased]: https://github.com/Icenux/hand-written-icons/commits/main
[1.2.2]: https://github.com/Icenux/hand-written-icons/releases/tag/v1.2.2
[1.2.1]: https://github.com/Icenux/hand-written-icons/releases/tag/v1.2.1
[1.2.0]: https://github.com/Icenux/hand-written-icons/releases/tag/v1.2.0

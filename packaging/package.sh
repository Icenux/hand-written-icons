#!/usr/bin/env bash
# Vyrobí soubory vydání do dist/release/: hand-written-icon-theme_all.deb a Arch balíček
# hand-written-icon-theme-VERZE-1-any.pkg.tar.zst. SHA256SUMS podepisuje až lokálně
# icenux-app-sign-upload.sh (podpisový klíč se na GitHub nikdy nedostane).
#
# Volání: packaging/package.sh VERZE      (nfpm v PATH; VERZE musí odpovídat package.json, s "v" i bez)
set -euo pipefail
umask 022
cd "$(dirname "$0")/.."

VERSION=${1:?použití: packaging/package.sh VERZE}
VERSION=${VERSION#v}
export VERSION
declared=$(sed -n 's/.*"version": "\(.*\)".*/\1/p' package.json | head -1)
[ "$declared" = "$VERSION" ] || { echo "Verze v package.json ($declared) ≠ $VERSION" >&2; exit 1; }
[ -f icons/desktop/HandWritten/index.theme ] || { echo "Chybí icons/desktop/HandWritten (make icons)" >&2; exit 1; }
# balíček přebírá oprávnění souborů; zdroje s právem zápisu pro skupinu (664) do systému nepatří
chmod -R go-w icons/desktop/HandWritten packaging/files LICENSE-MIT
out=dist/release
rm -rf "$out" && mkdir -p "$out"

nfpm package --config packaging/nfpm.yaml --packager deb --target "$out/hand-written-icon-theme_all.deb"
nfpm package --config packaging/nfpm.yaml --packager archlinux --target "$out/"
# nfpm 2.49.0 zapisoval složkám z "type: tree" do .MTREE režim i s bitem typu (20000000755 místo 755);
# pacman pak u každé hlásil "Permissions mismatch". Režim smí mít nejvýš čtyři číslice.
bad=$(tar --zstd -xOf "$out"/hand-written-icon-theme-*.pkg.tar.zst .MTREE | gzip -dc | grep -acE 'mode=[0-9]{5,}' || true)
[ "$bad" -eq 0 ] || { echo "Arch balíček: $bad položek v .MTREE má chybný režim (starý nfpm?)" >&2; exit 1; }
(cd "$out" && sha256sum hand-written-icon-theme_all.deb hand-written-icon-theme-*.pkg.tar.zst > SHA256SUMS)
ls -l "$out"

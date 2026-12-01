#!/bin/sh
# Po instalaci i aktualizaci balíčku: obnoví cache ikon a nastaví zdroj balíčků Icenux (společný
# APT repozitář aplikací Icenux), aby další verze přicházely s `apt upgrade`.
# Soubory zdroje nepatří balíčku (víc aplikací Icenux by se v dpkg tloukly o jednu cestu):
# zapíše je tento skript, seznam jen když chybí, klíč vždy.
set -e
lib=/usr/lib/hand-written-icon-theme

if [ -d /etc/apt/sources.list.d ] && [ -f "$lib/icenux.asc" ]; then
    install -d /usr/share/keyrings
    install -m 644 "$lib/icenux.asc" /usr/share/keyrings/icenux.asc
    [ -e /etc/apt/sources.list.d/icenux.list ] ||
        install -m 644 "$lib/icenux.list" /etc/apt/sources.list.d/icenux.list
fi

# Cache ikon je jen urychlení; když nástroj chybí nebo selže, balíček se nainstaluje i tak.
if command -v gtk-update-icon-cache > /dev/null 2>&1; then
    gtk-update-icon-cache -f -t /usr/share/icons/HandWritten > /dev/null 2>&1 || true
fi
exit 0

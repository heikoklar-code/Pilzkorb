#!/bin/bash
# Packt alle Dateien, die auf den Webhoster gehören, in eine ZIP-Datei.
# Aufruf: bash quellen/umzug/paket.sh ZIEL.zip
# Nicht mit hinein: quellen/, CLAUDE.md, README.md, .git (Bauteile und Notizen).
# Dazu kommt die .htaccess (immer https, neue Versionen sofort laden) aus quellen/umzug/htaccess.txt.
set -e
cd "$(dirname "$0")/../.."
ZIEL="$(realpath -m "${1:-/tmp/wissenshof_upload.zip}")"
rm -f "$ZIEL"
zip -qr "$ZIEL" index.html manifest.webmanifest sw.js icon-192.png icon-512.png anleitung.pdf kochbuch.pdf img snd fonts -x "*.DS_Store"
T=$(mktemp -d); cp quellen/umzug/htaccess.txt "$T/.htaccess"; (cd "$T" && zip -q "$ZIEL" .htaccess); rm -rf "$T"
echo "Fertig: $ZIEL ($(du -h "$ZIEL" | cut -f1))"

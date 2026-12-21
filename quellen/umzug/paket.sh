#!/bin/bash
# Packt alle Dateien, die auf den Webhoster gehören, in eine ZIP-Datei.
# Aufruf: bash quellen/umzug/paket.sh ZIEL.zip
# Nicht mit hinein: quellen/, CLAUDE.md, README.md, .git (Bauteile und Notizen).
set -e
cd "$(dirname "$0")/../.."
ZIEL="${1:-/tmp/wissenshof_upload.zip}"
rm -f "$ZIEL"
zip -qr "$ZIEL" index.html manifest.webmanifest sw.js icon-192.png icon-512.png anleitung.pdf kochbuch.pdf img snd fonts -x "*.DS_Store"
echo "Fertig: $ZIEL ($(du -h "$ZIEL" | cut -f1))"

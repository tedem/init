#!/bin/sh
# Turns a card drawn by a script into an SVG, a PNG at twice the size, and a small PNG to check.
# Usage: render.sh <script.py> <folder> <name> [height, 640 by default]
set -eu
here=$(cd "$(dirname "$0")" && pwd)
script=$1; out=$(cd "$2" && pwd); name=$3; height=${4:-640}
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
python3 -I "$script" "$out/$name.svg"
xmllint --noout "$out/$name.svg"
cp "$here/fonts/InterVariable.woff2" "$tmp/"
{ echo '<!doctype html><style>@font-face{font-family:Inter;src:url(InterVariable.woff2);font-weight:100 900}body{margin:0;background:#000}svg{display:block}</style>'; cat "$out/$name.svg"; } > "$tmp/card.html"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --user-data-dir="$tmp/profile" --allow-file-access-from-files --hide-scrollbars --force-device-scale-factor=2 --window-size="1280,$height" --virtual-time-budget=2000 --screenshot="$out/$name.png" "file://$tmp/card.html" >/dev/null 2>&1
small="${TMPDIR:-/tmp}/$name-small.png"
sips -Z 480 "$out/$name.png" --out "$small" >/dev/null
ls -l "$out/$name.png" | awk '{print $5 " bytes"}'
echo "$small"

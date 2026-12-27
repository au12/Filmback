#!/bin/sh
# Puts the Film Lab together: the page, the films, photos to try them on, and what each camera
# brings along. Needs `make lab` in the cameras' repositories beside this one, or
# `lab/cameras.py fetch` and --pinned.
#
#     lab/build.sh build/site [--pinned]
#
# GPL-2.0-or-later. Part of Filmback.
set -e
cd "$(dirname "$0")/.."
OUT=${1:-build/site}
rm -rf "$OUT"; mkdir -p "$OUT/films" "$OUT/photos/small"
cp lab/page/* "$OUT/"
cp films/*.FLM films/LICENSE.md "$OUT/films/"
cp films/ORDER.TXT "$OUT/films/list.txt"
cp icon.png icon.svg "$OUT/"
cp lab/photos/*.jpg "$OUT/photos/"
cp lab/photos/small/*.jpg "$OUT/photos/small/"
python3 lab/cameras.py site "$OUT" $2
# so that a browser takes the new files at once, and not the ones it has kept
STAMP=$(cat lab/page/*.js lab/page/*.css "$OUT/cameras.json" | cksum | cut -d' ' -f1)
sed -i "s/\(style\.css\|lab\.js\)\"/\1?$STAMP\"/g" "$OUT/index.html"
sed -i "s/\(recipe\.js\|can\.js\|controls\.js\|engine\.js\|worker\.js\|roll\.js\|exif\.js\|cameras\.js\|crc\.js\|cameras\.json\)\"/\1?$STAMP\"/g" "$OUT"/*.js
echo "The page is in $OUT"

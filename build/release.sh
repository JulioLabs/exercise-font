#!/bin/sh
# Collect the release assets into release/: the font files, CSS, JSON maps and
# a zip with all of them plus the explorer, sample page and licence.
set -e
cd "$(dirname "$0")/.."
rm -rf release && mkdir -p release/sayso-exercises
cp dist/sayso-exercises.ttf dist/sayso-exercises.woff2 dist/sayso-exercises.css \
   dist/glyphmap.json dist/codepoints.json release/
cp dist/* OFL.txt release/sayso-exercises/
(cd release/sayso-exercises && TZ=UTC touch -t 202612160000 * && zip -X -q -r ../sayso-exercises.zip .)
rm -rf release/sayso-exercises
ls -la release

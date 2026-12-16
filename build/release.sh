#!/bin/sh
# Collect the release assets into release/:
#   - the full font: ttf, woff2, css, glyphmap.json, codepoints.json
#   - sayso-exercises.zip: the full font, the explorer, the sample page and the licence
#   - sayso-exercises-<category>.zip: one font holding a single category, with its css,
#     glyph map and the licence (same code points and class names as the full font)
set -e
cd "$(dirname "$0")/.."
stamp() { TZ=UTC touch -t 202612160000 "$@"; }
rm -rf release && mkdir -p release/tmp
cp dist/sayso-exercises.ttf dist/sayso-exercises.woff2 dist/sayso-exercises.css \
   dist/glyphmap.json dist/codepoints.json release/

mkdir release/tmp/sayso-exercises
cp dist/*.* OFL.txt release/tmp/sayso-exercises/
(cd release/tmp/sayso-exercises && stamp * && zip -X -q ../../sayso-exercises.zip *)

for css in dist/categories/*.css; do
  name=$(basename "$css" .css)
  mkdir release/tmp/"$name"
  cp dist/categories/"$name".* OFL.txt release/tmp/"$name"/
  (cd release/tmp/"$name" && stamp * && zip -X -q ../../"$name".zip *)
done
rm -rf release/tmp
ls -la release

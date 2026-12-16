#!/bin/sh
# Full build: drawings -> stroke sources -> outlines -> font + pages -> contact sheets.
set -e
cd "$(dirname "$0")"
PY=${PY:-.venv/bin/python}
$PY build/draw.py
$PY build/outline.py
$PY build/build.py
$PY build/sheet.py
$PY build/diagram.py

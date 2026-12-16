#!/bin/sh
# draw + outline + build + zoom preview of the given ids
set -e
cd "$(dirname "$0")/.."
PY=.venv/bin/python
$PY build/draw.py "$@" && $PY build/outline.py "$@" && $PY build/build.py && $PY build/sheet.py --zoom "$@"

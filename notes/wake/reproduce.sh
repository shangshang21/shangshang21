#!/bin/sh
# Run from any directory. Use a venv with numpy and Pillow installed.
set -eu
cd "$(dirname "$0")"
mkdir -p build
cxx=${CXX:-c++}
py=${PYTHON:-python3}
"$cxx" -O3 -ffp-contract=fast -std=c++17 wake.cpp -o build/wake

# Re, cells per diameter, output stem, step count, save vorticity, height / D
build/wake 20 24 build/a
build/wake 100 24 build/b
build/wake 100 32 build/c 73728 0 12
build/wake 100 24 build/d 55296 0 24
"$py" measure.py build/a.csv build/b.csv build/c.csv build/d.csv
"$py" render.py build build

#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1
python3 witnesses.py > "$work/witnesses.txt"
cd ../../lean
export LEAN_PATH="$work" LEAN_NUM_THREADS=1
lean --version
flags=(-j1 -DwarningAsError=true)
lean "${flags[@]}" -o "$work/Eighteen.olean" Eighteen.lean
lean "${flags[@]}" -c "$work/Fast.c" -o "$work/Fast.olean" Fast.lean
leanc -O3 -fPIC -shared -DLEAN_EXPORTING -o "$work/Fast.so" "$work/Fast.c"
lean "${flags[@]}" --load-dynlib="$work/Fast.so" -o "$work/AllTen.olean" AllTen.lean
lean "${flags[@]}" Mirror.lean
lean "${flags[@]}" --load-dynlib="$work/Fast.so" ToneSpacing.lean
python3 batch_genuine.py "$work/witnesses.txt" --jobs "${JOBS:-4}" --build "$work" --work "$work/run"
grep -Fq "theorem result : Report sample 2048 4629 10340 1835 :=" "$work/run/GenuineReport.lean"

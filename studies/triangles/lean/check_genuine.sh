#!/usr/bin/env bash
# Lean 4.19 full certificate of the counts listed in the genuine search.
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export LEAN_PATH="$work" LEAN_NUM_THREADS=1
lean --version
flags=(-j1 -DwarningAsError=true)
lean "${flags[@]}" -o "$work/Eighteen.olean" Eighteen.lean
lean "${flags[@]}" -c "$work/Fast.c" -o "$work/Fast.olean" Fast.lean
leanc -O3 -fPIC -shared -DLEAN_EXPORTING -o "$work/Fast.so" "$work/Fast.c"
lean "${flags[@]}" --load-dynlib="$work/Fast.so" -o "$work/AllTen.olean" AllTen.lean
python3 batch_genuine.py ../first-hit/genuine/witnesses.txt --jobs "${JOBS:-4}" --build "$work" --work "$work/run"
cmp GenuineReport.lean "$work/run/GenuineReport.lean"

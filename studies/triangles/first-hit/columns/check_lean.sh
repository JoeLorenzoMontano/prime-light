#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
src=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd ../../lean
export LEAN_PATH="$work" LEAN_NUM_THREADS=1
lean --version
flags=(-j1 -DwarningAsError=true)
lean "${flags[@]}" -o "$work/Eighteen.olean" Eighteen.lean
lean "${flags[@]}" -c "$work/Fast.c" -o "$work/Fast.olean" Fast.lean
leanc -O3 -fPIC -shared -DLEAN_EXPORTING -o "$work/Fast.so" "$work/Fast.c"
lean "${flags[@]}" --load-dynlib="$work/Fast.so" -o "$work/AllTen.olean" AllTen.lean
# Tighten the witness box to this experiment's radius. Leave prior studies intact.
sed 's/^def radius : Nat := 215519$/def radius : Nat := 120000/' Genuine.lean > "$work/Genuine.lean"
grep -Fxq 'def radius : Nat := 120000' "$work/Genuine.lean"
cp batch_genuine.py "$work/"
python3 "$work/batch_genuine.py" "$src/witnesses.txt" --jobs "${JOBS:-4}" --build "$work" --work "$work/run"
grep -Fq "theorem result : Report sample 4096 3352 2792 2285 :=" "$work/run/GenuineReport.lean"

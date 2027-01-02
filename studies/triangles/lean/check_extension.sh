#!/bin/bash
# Fresh build for the extension theorem and fourteen-reading witnesses, Lean 4.19.
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export LEAN_PATH="$work"
export LEAN_NUM_THREADS=1
parallelism=$(printenv JOBS || echo 4)
lean -j1 -DwarningAsError=true -o "$work/Eighteen.olean" Eighteen.lean
lean -j1 -DwarningAsError=true -c "$work/Fast.c" -o "$work/Fast.olean" Fast.lean
leanc -O3 -fPIC -shared -DLEAN_EXPORTING -o "$work/Fast.so" "$work/Fast.c"
for mod in AllTen TenData; do
    lean -j1 -DwarningAsError=true --load-dynlib="$work/Fast.so" -o "$work/$mod.olean" "$PWD/$mod.lean"
done
printf '%s\n' E{0..5} L{0..5} Fourteen Central RevisedTen | xargs -P "$parallelism" -I% bash -c 'lean -j1 -DwarningAsError=true --load-dynlib="$LEAN_PATH/Fast.so" -o "$LEAN_PATH/%.olean" "$PWD/%.lean" && echo "% OK"'
lean -j1 -DwarningAsError=true --load-dynlib="$work/Fast.so" "$PWD/Extension.lean"
lean -j1 -DwarningAsError=true "$PWD/SevenFilter.lean"

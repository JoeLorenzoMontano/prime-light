#!/bin/sh
# Run in the directory containing Eighteen.lean, Fast.lean and AllTen.lean.
# Lean 4.19.0, Linux; use a clean temporary path for all generated files.
set -eu
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export LEAN_PATH="$work"
lean -DwarningAsError=true -o "$work/Eighteen.olean" Eighteen.lean
lean -DwarningAsError=true -c "$work/Fast.c" -o "$work/Fast.olean" Fast.lean
leanc -O3 -fPIC -shared -DLEAN_EXPORTING -o "$work/Fast.so" "$work/Fast.c"
lean -DwarningAsError=true --load-dynlib="$work/Fast.so" -o "$work/AllTen.olean" AllTen.lean
lean -DwarningAsError=true --load-dynlib="$work/Fast.so" "$PWD/FreshTen.lean"
lean -DwarningAsError=true --load-dynlib="$work/Fast.so" "$PWD/RevisedTen.lean"
for f in SevenFilter.lean Obstruction.lean OrderedMoments.lean; do
  lean -DwarningAsError=true "$f"
done
lean -DwarningAsError=true --load-dynlib="$work/Fast.so" "$PWD/Third.lean"

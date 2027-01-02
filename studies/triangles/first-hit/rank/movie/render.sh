#!/usr/bin/env bash
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
out=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=2
g++ -O3 -std=c++17 -fopenmp -DENDPOINT "$src/../../isolation/pool.cpp" -o scan
python3 "$src/../plan.py" | sed -n '3p' | ./scan > trace
python3 "$src/data.py" trace
python3 "$src/film.py" run
python3 "$src/grid.py" run
printf "file 'part%02d.mp4'\n" 0 1 2 3 4 > first
printf "file 'grid%d.mp4'\n" 0 1 2 > grid
ffmpeg -loglevel error -n -f concat -safe 0 -i first -c copy -movflags +faststart -metadata title="Prime Light • The first ten-prime hit" "$out/PrimeLight-FirstHit.mp4"
ffmpeg -loglevel error -n -f concat -safe 0 -i grid -c copy -movflags +faststart -metadata title="Prime Light • The grid multiplier" "$out/PrimeLight-Grid.mp4"

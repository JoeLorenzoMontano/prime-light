#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=3
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp curves/{base,calc,ks,edges}.py "$work/"
g++ -std=c++17 -O3 -fopenmp curves/raw.cpp -o "$work/raw"
python3 "$work/edges.py" 512 32 | "$work/raw" 0 | cmp curves/coarse.txt -
echo "Half-resolution curve matched."
python3 "$work/edges.py" 1024 64 | "$work/raw" 19999 | cmp curves/fine.txt -
echo "Full integer-radius scans and simulated bands matched."
{ python3 "$work/calc.py"; python3 "$work/ks.py"; } | cmp curves/continuous.txt -
echo "Continuous clock checks matched."

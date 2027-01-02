#!/usr/bin/env bash
# Run each phase in a temporary directory. Do not overwrite the frozen record.
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
export OMP_NUM_THREADS=$(printenv OMP_NUM_THREADS || echo 6)
build_scan(){ g++ -std=c++17 -O3 -Wall -Wextra -fopenmp "$1" -o "$tmp/scan"; }
case "$1" in
  quick)
    python3 score.py >"$tmp/results" 2>"$tmp/verify"
    cmp results.csv "$tmp/results"
    cmp verify.txt "$tmp/verify"
    python3 curve.py | cmp curve.csv -
    python3 chart.py | cmp coverage.svg -
    g++ -std=c++17 -O3 -Wall -Wextra norm.cpp -o "$tmp/norm"
    python3 norm.py "$tmp/norm" | cmp norm.txt -
    ;;
  forecast)
    python3 inputs.py forecast | cmp forecast.csv -
    ;;
  search)
    build_scan ../validation/count.cpp
    python3 inputs.py jobs | "$tmp/scan" | awk '$3==10' | sort -k1,1n -k2,2n >"$tmp/list"
    (cd "$tmp" && python3 "$here/score.py" list)
    for f in points*.txt; do cmp "$f" "$tmp/$f"; done
    ;;
  audit)
    patch -s -o "$tmp/audit.cpp" ../validation/audit.cpp <audit.patch
    build_scan "$tmp/audit.cpp"
    python3 inputs.py jobs | awk '++n[$1]<=16 {print $1,$2,$3,$4,10,$7}' |
        "$tmp/scan" | sort -k1,1n -k2,2n | cmp direct.txt -
    ;;
  earlier)
    cd ../density
    g++ -std=c++17 -O3 wheel.cpp -o "$tmp/wheel"
    python3 calibration.py "$tmp/wheel" | cmp calibration.txt -
    ;;
  *) echo "Choose quick, forecast, search, audit or earlier." >&2; exit 2 ;;
esac
echo "Passed $1"

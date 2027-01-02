#!/usr/bin/env bash
# Compare in a disposable directory. The archive is never overwritten.
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
export OMP_NUM_THREADS=$(printenv OMP_NUM_THREADS || echo 6)
compile(){ g++ -O3 -std=c++17 -fopenmp -Wall -Wextra -I"$here" "$1" -o "$tmp/scan"; }
sha256sum -c frozen.sha256
case "$1" in
  quick)
    python3 score.py >"$tmp/results" 2>"$tmp/check"
    cmp results.csv "$tmp/results"
    cmp verification.txt "$tmp/check"
    python3 followup_score.py | cmp followup_results.txt -
    python3 -I -B moments.py | cmp moments.txt -
    python3 chart.py | cmp rate.svg -
    ;;
  forecast)
    (cd "$tmp" && python3 "$here/design_holdout.py" && python3 "$here/followup.py" forecast >followup.csv)
    for file in scales.txt forecast.csv followup.csv; do cmp "$file" "$tmp/$file"; done
    ;;
  prime)
    compile ../validation/count.cpp
    python3 jobs.py prime | "$tmp/scan" | awk '$3==10' | sort -k1,1n -k2,2n >"$tmp/list"
    cat hits{13,17,20,24,27}.txt | cmp "$tmp/list" -
    ;;
  audit)
    patch -s -o "$tmp/audit.cpp" ../validation/audit.cpp <audit.patch
    compile "$tmp/audit.cpp"
    python3 jobs.py audit | "$tmp/scan" >"$tmp/list"
    python3 score.py "$tmp/list" >"$tmp/results" 2>"$tmp/check"
    cmp results.csv "$tmp/results"
    cmp audit.txt "$tmp/check"
    ;;
  rough)
    patch -s -o "$tmp/rough.cpp" ../validation/count.cpp <rough.patch
    compile "$tmp/rough.cpp"
    python3 jobs.py rough | TRACE_ROUGH=1 "$tmp/scan" 2>"$tmp/trace" | sort -k1,1n -k2,2n | cmp histogram.txt -
    python3 rough_audit.py <"$tmp/trace" | cmp rough_audit.txt -
    python3 -I -B ../checks/check_radial.py "$tmp/trace" | cmp ../checks/check_radial.txt -
    ;;
  followup)
    compile ../validation/count.cpp
    python3 followup.py jobs | "$tmp/scan" | awk '$3==10' | sort -k1,1n -k2,2n >"$tmp/list"
    (cd "$tmp" && python3 "$here/followup_score.py" list)
    for file in repeat{14,15}.txt; do cmp "$file" "$tmp/$file"; done
    ;;
  *) echo "Choose quick, forecast, prime, audit, rough or followup." >&2; exit 2 ;;
esac
echo "Passed $1"

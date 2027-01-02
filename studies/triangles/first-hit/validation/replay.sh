#!/usr/bin/env bash
# Run from any directory. Do not overwrite the archived observations or forecasts.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export OMP_NUM_THREADS=$(printenv OMP_NUM_THREADS || echo 6)
export OPENBLAS_NUM_THREADS=1
export LC_ALL=C
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c frozen.sha256
sha256sum -c grid_frozen.sha256
case "${1:-}" in
  quick)
    python3 score.py --output "$tmp/results.csv"
    cmp "$tmp/results.csv" results.csv
    python3 graph_data.py | cmp ../../../../first-hit-data.js -
    python3 coverage.py | cmp coverage.svg -
    python3 grid.py | cmp grid.csv -
    ;;
  grid)
    here=$PWD
    ( cd "$tmp"
      python3 "$here/grid_trial.py" forecast
      cmp grid_forecast.csv "$here/grid_forecast.csv"
      python3 "$here/grid_trial.py" measure | tee grid_verification.txt
      cmp grid_trial.csv "$here/grid_trial.csv"
      cmp grid_verification.txt "$here/grid_verification.txt"
    )
    ;;
  search)
    g++ -std=c++17 -O3 -Wall -Wextra -fopenmp count.cpp -o "$tmp/count"
    python3 jobs.py | "$tmp/count" | sort -k1,1n -k2,2n -k3,3n >"$tmp/counts.txt"
    cmp counts.txt "$tmp/counts.txt"
    python3 score.py --counts "$tmp/counts.txt" --output "$tmp/results.csv"
    cmp results.csv "$tmp/results.csv"
    ;;
  audit)
    g++ -std=c++17 -O3 -Wall -Wextra -fopenmp audit.cpp -o "$tmp/audit"
    python3 audit_jobs.py | "$tmp/audit" | sort -k1,1n -k2,2n -k3,3n >"$tmp/direct.txt"
    python3 score.py --audit "$tmp/direct.txt" --output "$tmp/results.csv"
    cmp results.csv "$tmp/results.csv"
    ;;
  *)
    echo "Choose quick, grid, search or audit." >&2
    exit 2
    ;;
esac

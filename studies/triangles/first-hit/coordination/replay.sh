#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-8}"
export PYTHONDONTWRITEBYTECODE=1
case "${1:-}" in
  --quick) ;;
  --lean)
    cd ../../lean
    lean --version
    for file in AngleLock GridParity ParityFinite; do
        lean -DwarningAsError=true "$file.lean"
    done
    exit 0 ;;
  "")
    for job in parity compare; do
        g++ -std=c++17 -O3 -Wall -Wextra -Werror -fopenmp "$job.cpp" -o "$work/$job"
        "$work/$job" > "$work/$job.txt"
        cmp "$job.txt" "$work/$job.txt"
    done ;;
  *) echo "Usage: bash replay.sh [--quick|--lean]" >&2; exit 2 ;;
esac
python3 verify.py | cmp verify.txt -
python3 ../checks/check_modular.py | cmp ../checks/check_modular.txt -
echo "Checks passed."

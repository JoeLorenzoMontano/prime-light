#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
python3 ../checks/check_isolation.py | cmp ../checks/check_isolation.txt -
python3 ../checks/check_isolated.py | cmp ../checks/check_isolated.txt -
python3 ../halves/plan.py | cmp ../halves/locked.txt -
python3 ../halves/plan.py jobs > "$work/jobs"
echo "$(awk '/^jobs_sha256 /{print $2}' ../halves/locked.txt)  $work/jobs" | sha256sum -c -
if [[ -n ${WINDOW_TRACE:-} ]]; then
    trace=$(realpath "$WINDOW_TRACE")
else
    trace="$work/trace"
    sed 's/t.R10!=252000/t.R10!=150000/' ../isolation/pool.cpp > "$work/scan.cpp"
    g++ -I../isolation -std=c++17 -O3 -fopenmp -DENDPOINT "$work/scan.cpp" -o "$work/scan"
    "$work/scan" < "$work/jobs" > "$trace"
fi
python3 ../halves/extract_halves.py "$trace" "$work"
cmp ../halves/counts.txt "$work/counts.txt"
cmp ../halves/witnesses.txt "$work/witnesses.txt"
python3 energy.py "$trace" | cmp results.txt -
python3 six.py "$trace" | cmp six.txt -
echo 'Geometry, archived sample, finite inequalities and six-position tables matched.'

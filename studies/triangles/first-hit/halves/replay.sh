#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-8} OPENBLAS_NUM_THREADS=1
case "${1:-}" in
    --quick|"") ;;
    *) exit 2 ;;
esac

python3 plan.py jobs > "$work/jobs"
python3 plan.py | cmp locked.txt -
digest=$(awk '/^jobs_sha256 / {print $2}' locked.txt)
echo "$digest  $work/jobs" | sha256sum -c -
python3 extract_halves.py
python3 analysis.py | cmp results.txt -
python3 certify.py | cmp certified.txt -
python3 parts.py | cmp decomposition.txt -
python3 ../checks/check_joint.py | cmp ../checks/check_joint.txt -
python3 ../checks/check_band_marks.py | cmp ../checks/check_band_marks.txt -
echo 'Plan, tables, witnesses, reference probabilities and supporting calculations passed.'
if [[ ${1:-} == --quick ]]; then exit 0; fi
if [[ -n ${HALVES_TRACE:-} ]]; then
    cp "$HALVES_TRACE" "$work/trace"
else
    sed 's/t.R10!=252000/t.R10!=150000/' ../isolation/pool.cpp > "$work/scan.cpp"
    g++ -I../isolation -std=c++17 -O3 -fopenmp -DENDPOINT "$work/scan.cpp" -o "$work/scan"
    "$work/scan" < "$work/jobs" > "$work/trace"
fi
python3 extract_halves.py "$work/trace" "$work"
cmp counts.txt "$work/counts.txt"
cmp witnesses.txt "$work/witnesses.txt"
python3 parts.py "$work/trace" "$work/parts.txt"
cmp parts.txt "$work/parts.txt"
python3 ../checks/check_halfswap.py "$work/trace" | cmp swaps.txt -
# Reuse the independently expanded norms with this study's step list and radius.
cp ../columns/{labels,extract}.py "$work/"
ln -s "$PWD/plan.py" "$work/plan.py"
python3 "$work/labels.py" "$work/trace" | cmp labels.txt -
python3 ../probe/check_subset.py | sed 's/assert(j==18/assert(j==19/' > "$work/direct.cpp"
g++ -std=c++17 -O3 "$work/direct.cpp" -o "$work/direct"
"$work/direct" < "$work/jobs" > "$work/boxes"
python3 ../probe/check_subset.py "$work/jobs" "$work/trace" "$work/boxes" | cmp subset.txt -
echo 'Candidate totals, retained cells, sign counts, swaps and four full boxes passed.'

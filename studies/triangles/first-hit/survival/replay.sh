#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS="${OMP_NUM_THREADS:-8}"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 plan.py | cmp locked.txt -
python3 score.py | cmp results.txt -
python3 test_mesh.py
python3 budget.py | cmp budget.txt -
lean -DwarningAsError=true ../../lean/HazardFloor.lean | cmp floor.txt -
lean -DwarningAsError=true ../../lean/GapConic.lean | cmp conic.txt -
echo 'Plan, scores, rational certificates and Lean identities passed.'
if [[ $# == 0 ]]; then exit 0; fi
[[ $# == 1 && $1 == --full ]] || { echo 'Usage: bash replay.sh [--full]' >&2; exit 2; }
python3 plan.py jobs > "$work/jobs"
bash ../forecast/build.sh "$work"
trace="${SURVIVAL_TRACE:-$work/trace}"
if [[ -z "${SURVIVAL_TRACE:-}" ]]; then
    "$work/scan" < "$work/jobs" > "$trace"
fi
python3 collect.py "$trace" "$work"
for name in stages flags small witnesses; do cmp "$name.txt" "$work/$name.txt"; done
python3 ../forecast/check.py "$trace" "$work/jobs" | cmp independent.txt -
"$work/direct" < "$work/jobs" > "$work/boxes"
python3 ../probe/check_subset.py "$work/jobs" "$trace" "$work/boxes" | cmp subset.txt -
# The values() helper in extract uses only R. Drop an unused import from its old plan.
cp ../columns/labels.py plan.py "$work/"
sed 's/import HERE, R/import R/' ../columns/extract.py > "$work/extract.py"
python3 "$work/labels.py" "$trace" | cmp labels.txt -
python3 mesh.py "$trace" | cmp mesh.txt -
echo 'Trace, independent counts, four direct boxes, labels and meshes passed.'

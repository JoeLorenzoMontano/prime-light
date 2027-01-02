#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
python3 plan.py | cmp locked.txt -
python3 terminal.py | cmp terminal.txt -
python3 test_audit.py
lean -DwarningAsError=true ../../lean/LevelLoss.lean | cmp formal.txt -
lean -DwarningAsError=true ../../lean/SharedLoss.lean | cmp shared.txt -
lean -DwarningAsError=true ../../lean/SelectedThree.lean | cmp three.txt -
echo 'Plan, endpoint arithmetic, synthetic audits and three Lean inequalities passed.'
if [[ $# == 0 ]]; then exit 0; fi
[[ $# == 1 && $1 == --full ]] || { echo 'Usage: bash replay.sh [--full]' >&2; exit 2; }
python3 caps.py | cmp caps.txt -
python3 plan.py jobs > "$work/jobs"
bash build.sh "$work"
trace="${LEVEL_TRACE:-$work/trace}"
if [[ -z "${LEVEL_TRACE:-}" ]]; then "$work/scan" < "$work/jobs" > "$trace"; fi
python3 collect.py "$trace" "$work"
for name in flags small stages witnesses; do cmp "$name.txt" "$work/$name.txt"; done
python3 ../forecast/check.py "$trace" "$work/jobs" | cmp independent.txt -
"$work/direct" < "$work/jobs" > "$work/boxes"
python3 ../probe/check_subset.py "$work/jobs" "$trace" "$work/boxes" | cmp subset.txt -
cp ../columns/labels.py plan.py "$work/"
sed 's/import HERE, R/import R/' ../columns/extract.py > "$work/extract.py"
python3 "$work/labels.py" "$trace" | cmp labels.txt -
python3 stagebins.py "$trace" > "$work/bins"
python3 audit.py "$work/bins" "$work/probes" | cmp results.txt -
cmp probes.txt "$work/probes"
python3 diagnose.py "$work/bins" | cmp diagnostics.txt -
python3 selected.py "$work/bins" | cmp selected.txt -
python3 before.py "$trace" | cmp before.txt -
echo 'Sieve constants, search data, direct boxes, labels, probes and diagnostics passed.'

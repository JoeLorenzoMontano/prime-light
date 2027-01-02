#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-6}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 plan.py > "$work/jobs"
echo "b766f8d5973f3ab81c0a7cf5939ec7f984fdd96351eb792caf481c2c097c2759  $work/jobs" | sha256sum -c -
python3 score.py | cmp results.txt -
python3 follow.py | cmp follow-results.txt -
python3 shuffle.py | cmp shuffle.txt -
python3 radius.py | cmp radius.txt -
python3 ../checks/check_gap.py | cmp ../checks/check_gap.txt -
python3 ../checks/check_clock.py | cmp ../checks/check_clock.txt -
(cd .. && python3 checks/check_ranks.py) | cmp ../checks/check_ranks.txt -
echo 'Frozen sample, statistics and finite identities matched.'
if [[ ${1:-} == --quick ]]; then exit 0; fi
g++ -O3 -std=c++17 conditional_counts.cpp -o "$work/tail"
python3 direct_null.py "$work/tail" 1452 268897 | cmp tail_enclosure.txt -
if [[ -z ${FRESH_TRACE:-} || -z ${TRACE19:-} ]]; then
    g++ -std=c++17 -O3 -fopenmp -DENDPOINT ../isolation/pool.cpp -o "$work/scan"
fi
if [[ -z ${FRESH_TRACE:-} ]]; then
    FRESH_TRACE="$work/fresh"
    "$work/scan" < "$work/jobs" > "$FRESH_TRACE"
fi
python3 verify.py "$FRESH_TRACE" | cmp follow.txt -
python3 ../probe/check_subset.py | sed 's/assert(j==18/assert(j==19/' > "$work/sub.cpp"
g++ -std=c++17 -O3 "$work/sub.cpp" -o "$work/sub"
"$work/sub" < "$work/jobs" > "$work/subset"
python3 ../probe/check_subset.py "$work/jobs" "$FRESH_TRACE" "$work/subset" | cmp subset.txt -
echo 'Follow-up search, individual labels and four independent boxes matched.'
if [[ ${1:-} == --fresh ]]; then exit 0; fi
if [[ -z ${TRACE18:-} ]]; then
    TRACE18="$work/first"
    sed -e 's/t.j0!=19/t.j0!=18/' -e 's/t.R10!=252000/t.R10!=215519/' ../isolation/pool.cpp > "$work/first.cpp"
    g++ -I../isolation -std=c++17 -O3 -fopenmp -DENDPOINT "$work/first.cpp" -o "$work/scan18"
    python3 ../probe/design.py jobs | "$work/scan18" > "$TRACE18"
fi
if [[ -z ${TRACE19:-} ]]; then
    TRACE19="$work/second"
    python3 ../isolation/plan.py jobs | "$work/scan" > "$TRACE19"
fi
python3 extract.py "$TRACE18" "$TRACE19" | cmp ranks.txt -
echo 'Archived ranks matched.'

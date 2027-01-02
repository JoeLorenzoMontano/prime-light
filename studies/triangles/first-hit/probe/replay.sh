#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 design.py | cmp forecast.txt -
python3 design.py jobs > "$work/jobs"
python3 mask.py | cmp bound.txt -
python3 integers.py | cmp integers.txt -
python3 positions.py | cmp positions.txt -
python3 chart.py | cmp bands.svg -
for test in check_frontier check_marked check_cubes; do
    python3 "../checks/$test.py" | cmp "../checks/$test.txt" -
done
echo 'Recorded bounds, interval calculations and mathematical checks matched.'
if [[ ${1:-} == --quick ]]; then exit 0; fi
here=$PWD
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-6}
sed -e 's/t.j0!=19/t.j0!=18/' -e 's/t.R10!=252000/t.R10!=215519/' ../isolation/pool.cpp > "$work/search.cpp"
g++ -I../isolation -std=c++17 -O3 -fopenmp -DENDPOINT "$work/search.cpp" -o "$work/near"
g++ -I../isolation -std=c++17 -O3 -fopenmp "$work/search.cpp" -o "$work/prime"
"$work/near" < "$work/jobs" > "$work/trace"
python3 mask.py "$work/trace" | cmp masked.txt -
"$work/prime" < "$work/jobs" > "$work/out"
python3 check_subset.py > "$work/sub.cpp"
g++ -std=c++17 -O3 "$work/sub.cpp" -o "$work/sub"
"$work/sub" < "$work/jobs" > "$work/subset"
python3 check_subset.py "$work/jobs" "$work/trace" "$work/subset" | cmp check_subset.txt -
mkdir "$work/new"
ln -s "$here/../isolation" "$work/isolation"
cp masked.txt "$work/new"
(cd "$work/new" && python3 "$here/score_all.py" ../trace ../out) | cmp results.txt -
for f in histograms.txt witnesses.txt; do cmp "$work/new/$f" "$f"; done
echo 'New sample matched.'
if [[ ${1:-} == --new ]]; then exit 0; fi
if [[ -n ${ARCHIVE_TRACE:-} ]]; then
    cp "$ARCHIVE_TRACE" "$work/old"
else
    g++ -std=c++17 -O3 -DENDPOINT -fopenmp ../isolation/pool.cpp -o "$work/earlier"
    python3 ../isolation/plan.py jobs | "$work/earlier" > "$work/old"
fi
(cd "$work/new" && python3 "$here/positions.py" ../trace ../old) | cmp positions.txt -
for f in positions18.txt positions19.txt; do cmp "$work/new/$f" "$f"; done
python3 shells.py "$work/trace" "$work/old" | cmp shells.txt -
(cd .. && python3 checks/marked_trace.py "$work/old") | cmp ../checks/marked_trace.txt -
echo 'Paired summaries and archived comparison matched.'

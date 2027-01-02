#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for j in 18 19; do
    python3 plan.py "$j" > "$work/jobs$j"
    digest=$(awk -v j="$j" '$2==j {print $8}' PLAN.md | tr -d '\140')
    test "${#digest}" = 64
    echo "$digest  $work/jobs$j" | sha256sum -c -
done
python3 score.py | cmp results.txt -
echo 'Job hashes, recorded hits and test results matched.'
if [[ ${1:-} == --quick ]]; then exit 0; fi
for j in 18 19; do
    ref=TRACE$j
    if [[ -n ${!ref:-} ]]; then
        ln -s "$(realpath "${!ref}")" "$work/trace$j"
    else
        src=../isolation/pool.cpp
        if [[ $j == 18 ]]; then
            sed -e 's/t.j0!=19/t.j0!=18/' -e 's/t.R10!=252000/t.R10!=215519/' "$src" > "$work/scan18.cpp"
            src="$work/scan18.cpp"
        fi
        g++ -I../isolation -std=c++17 -O3 -fopenmp -DENDPOINT "$src" -o "$work/scan$j"
        "$work/scan$j" < "$work/jobs$j" > "$work/trace$j"
    fi
    python3 verify.py "$j" "$work/trace$j" | cmp "lists$j.txt" -
    python3 ../probe/check_subset.py | sed "s/assert(j==18/assert(j==$j/" > "$work/sub$j.cpp"
    g++ -std=c++17 -O3 "$work/sub$j.cpp" -o "$work/sub$j"
    "$work/sub$j" < "$work/jobs$j" > "$work/subset$j"
    python3 ../probe/check_subset.py "$work/jobs$j" "$work/trace$j" "$work/subset$j" | cmp "subset$j.txt" -
    echo "Band $j matched, including all recorded labels and the four independent boxes."
done
(cd .. && python3 third/audit.py "$work/jobs18" "$work/trace18" "$work/jobs19" "$work/trace19") | cmp audit.txt -
echo 'Independent direct ranking and both integer tail recurrences matched.'

#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for file in minimum.original.cpp ../minimum.cpp ../fourteen.cpp count10.cpp count14.cpp; do
    g++ -O3 -fopenmp -std=c++17 -Wno-return-type -DSOURCE="\"$file\"" test_filter.cpp -o "$tmp/test"
    if [ "$file" = minimum.original.cpp ]; then
        status=0
        "$tmp/test" || status=$?
        [ "$status" -eq 1 ]
    else
        "$tmp/test"
    fi
done

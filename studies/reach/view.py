"""Compile small, integer-only inputs for the browser from two study archives."""
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent


def compile_data():
    with (ROOT/'records.csv').open() as f:
        rows = [[int(r['residue']), r['bits'], list(map(int, r['scaled_totals'].split()))]
                for r in csv.DictReader(f) if r['grid']=='A']
    with (ROOT.parent/'sixes'/'runs.csv').open() as f:
        starts = sorted([[int(r['start']),int(r['m']),int(r['solutions'])] for r in csv.DictReader(f)])
    assert len(rows)==16 and len(starts)==5020
    compact = lambda x: json.dumps(x,separators=(',',':'))
    return 'const WAVES='+compact(rows)+';\nconst CASES='+compact(starts)+';\n'


if __name__=='__main__':
    dest = ROOT/'waves.js'
    if '--check' in sys.argv:
        assert dest.read_text()==compile_data()
        print('All 5,020 runs and 4,576 direct readings match the page.')
    else:
        dest.write_text(compile_data())

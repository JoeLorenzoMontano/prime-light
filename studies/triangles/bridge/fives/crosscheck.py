"""Check for missed smaller radii with the alternative tiled enumeration.
Use the exact positive checks separately. Requires check_radius.cpp compiled.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
from check_data import read_rows

here = Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('binary',type=Path)
p.add_argument('--jobs',type=int, default=2)
p.add_argument('--spot', action='store_true')
args=p.parse_args()
rows = read_rows(here/'revised/base.txt')+read_rows(here/'revised/fresh.txt')
assert len(rows)==2555
spot={19,3343,6637,16633,21589,22027,39079,41131}
def check(row):
    h,a,b,c,d = row
    cap = max(a,abs(b))-1
    res = subprocess.run([str(args.binary.resolve()),str(h),str(cap)],
                         text=True, capture_output=True, check=False)
    if res.returncode!=1 or res.stdout.strip()!=f'No success for h={h} through {cap}':
        raise ValueError((h,cap,res.returncode,res.stdout,res.stderr))
    if h in spot:
        positive=subprocess.run([str(args.binary.resolve()),str(h),str(cap+1)],
                                text=True, capture_output=True, check=True)
        if not positive.stdout.startswith(f'h={h} min={cap+1} '):
            raise ValueError(positive.stdout)
        print(positive.stdout.strip(),flush=True)
    return 1
if args.spot:
    rows = [row for row in rows if row[0] in spot]
with ThreadPoolExecutor(max_workers=args.jobs) as pool:
    for i,_ in enumerate(pool.map(check,rows),1):
        if i%200==0:
            print(f'Checked {i} lower boxes',flush=True)
print(f'PASS: {len(rows)} lower boxes empty. Also reproduced eight positive examples.')

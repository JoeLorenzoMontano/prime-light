"""Verify complete input coverage and positive witnesses, then score the frozen models."""
import argparse
import csv
from collections import defaultdict, Counter
from math import sqrt, comb
from pathlib import Path
from sympy import isprime

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def labels(a,b,c,d,k):
    # Compute every reading both directly and by the central-pair recurrence.
    h = c*c+3*d*d
    def value(m,r):
        return (m*a-3*r*d)**2 + 3*(m*b+r*c)**2
    p,q = value(1,1), value(1,-1)
    out = [p,q]
    for m in (5,25)[:(k-2)//4]:
        row = [5*((5-i)*p+i*q)-12*h*i*(5-i) for i in range(1,5)]
        assert row==[value(m,r) for r in (3,1,-1,-3)]
        out.extend(row)
        p,q = row[1:3]
    return out


def read_counts(path,steps,caps):
    boxes = {}
    for line in Path(path).read_text().splitlines():
        j,h,k,cap,n,*raw = map(int,line.split())
        assert h in steps and steps[h][0]==j and (h,k) not in boxes
        assert len(raw)==2*n and cap==caps[j,k]
        points = list(zip(raw[::2], raw[1::2]))
        assert points==sorted(set(points))
        assert all(0<a<=cap and -cap<=b<=cap for a,b in points)
        boxes[h,k] = set(points)
    assert set(boxes)=={(h,k) for h in steps for k in (2,6,10)}
    return boxes


def select(points, radius):
    return {(a,b) for a,b in points if max(a,abs(b))<=radius}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--audit',help='Compare the direct-residue enumeration.')
    parser.add_argument('--counts',default='counts.txt')
    parser.add_argument('--output',default='results.csv')
    args = parser.parse_args()
    steps = {}
    for line in Path('bands.txt').read_text().splitlines():
        j,h,c,d = map(int,line.split())
        assert h not in steps and c>0 and d>0 and h==c*c+3*d*d
        assert 4**j<h<=4**(j+1) and h%6==1 and isprime(h)
        steps[h]=(j,c,d)
    assert Counter(j for j,_,_ in steps.values())=={12:768,18:768,23:512,26:256}
    old = {int(line.split()[1]) for line in Path('../sample/bands.txt').read_text().splitlines()}
    assert not old.intersection(steps)
    with open('predictions.csv') as f:
        forecasts = list(csv.DictReader(f))
    assert len(forecasts)==120
    caps = {(int(r['j']),int(r['k'])): int(r['radius']) for r in forecasts
            if r['model']=='integrated' and r['multiplier']=='2.0'}
    boxes = read_counts(args.counts,steps,caps)
    total = 0
    for (h,k),points in boxes.items():
        j,c,d = steps[h]
        if k>2:
            assert select(points,caps[j,k-4])<=boxes[h,k-4]
        for a,b in points:
            values = labels(a,b,c,d,k)
            assert len(values)==k and len(set([h]+values))==k+1
            assert all(7<v<2**64 and isprime(v) for v in values), (h,k,a,b)
            total += k
    print('Checked',len(steps),'scales,',len(boxes),'boxes,',sum(map(len,boxes.values())),
          'starts and',total,'prime readings, counting each depth separately.')
    if args.audit:
        small = {(int(r['j']),int(r['k'])): int(r['radius']) for r in forecasts
                 if r['model']=='integrated' and r['multiplier']==('1.0' if r['k']=='10' else '2.0')}
        audit = read_counts(args.audit,steps,small)
        for (h,k),points in audit.items():
            assert points==select(boxes[h,k],small[steps[h][0],k]), (h,k)
        print('Direct residue enumeration matches every witness in',len(audit),
              'boxes. Ten-prime audit stops at the primary cutoff.')
    pools = defaultdict(list)
    with open(args.output,'w') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(['band','k','model','multiplier','radius','n','scales','expected_scales',
                    'sd_scales','residual_sd','starts','expected_starts','pairs','expected_pairs'])
        def output(key,band,rad,n,obs,exp,sd,starts,est,pairs,ep):
            z = (obs-exp)/sd
            w.writerow([band,*key,rad,n,obs,f'{exp:.5f}',f'{sd:.5f}',f'{z:.4f}',
                        starts,f'{est:.5f}',pairs,f'{ep:.5f}'])
            if band=='all' and key==(10,'integrated','1.0'):
                print(f'Primary: {obs}/{n}, forecast {exp:.4f}, reference SD {sd:.4f}, '
                      f'residual {z:+.4f} reference SD. Flag = {abs(z)>2}.')
        for r in forecasts:
            j,k,rad,n=map(int,(r['j'],r['k'],r['radius'],r['n']))
            key = (k,r['model'],r['multiplier'])
            assert rad<=caps[j,k]
            sizes = [len(select(boxes[h,k],rad)) for h,step in steps.items() if step[0]==j]
            assert len(sizes)==n
            vals = [n,sum(x>0 for x in sizes),float(r['expected_scales']),
                    float(r['sd_scales']),sum(sizes),float(r['expected_starts']),
                    sum(comb(x,2) for x in sizes),float(r['expected_pairs'])]
            pools[key].append(vals)
            output(key,j,rad,*vals)
        for key,values in pools.items():
            assert len(values)==4
            totals = list(map(sum,zip(*values)))
            totals[3] = sqrt(sum(row[3]**2 for row in values))
            output(key,'all','',*totals)


if __name__=='__main__':
    main()

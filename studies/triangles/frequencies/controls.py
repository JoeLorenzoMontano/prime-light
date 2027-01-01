"""Probe the original 1,000 zeta-zero ordinates at stretch-related scales.

Run with Python 3.10+, standard library. See CONTROLS.md for definitions and
bounds. No prime labels enter the zero-side readout. The control side uses
the explicit formula and a separate prime-power sieve.
"""
import argparse
import csv
from math import (ceil, comb, cos, cosh, exp, factorial, floor, fsum,
                  log, pi, sin, sinh, sqrt)
from pathlib import Path

HERE = Path(__file__).resolve().parent
WIDTH = .02
PROBES = list(range(2, 50)) + [7/5, 49/25, 125, 175, 245, 343, 625, 1225, 2401]
ORDERS = (8, 10, 12)


def read_heights(path):
    with path.open(newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    if [int(r['index']) for r in rows] != list(range(1, 1001)):
        raise ValueError('Expected the first 1,000 indexed zeros')
    g = [float(r['gamma']) for r in rows]
    if not (14 < g[0] < 15 and 1419 < g[-1] < 1420 and
            all(a < b for a,b in zip(g, g[1:]))):
        raise ValueError('Unexpected ordinates')
    return g


def density(u, k):
    """Density of the sum of k independent uniforms on [-WIDTH/k, WIDTH/k]."""
    if abs(u) >= WIDTH:
        return 0.
    length = 2*WIDTH/k
    v = (WIDTH-abs(u))/length
    return fsum((-1)**j*comb(k,j)*(v-j)**(k-1)
                for j in range(floor(v)+1))/(length*factorial(k-1))


def measure(q, k, g):
    """Read the zero data with the Guinand–Weil archimedean and pole terms."""
    x = log(q)
    if x <= WIDTH:
        raise ValueError('The two frequency windows must stay away from zero')
    a = WIDTH/k
    def moment(b):
        return (sinh(a*b)/(a*b))**k
    pole = 2*cosh(x/2)*moment(.5)
    arch = fsum(exp(-(2*j+.5)*x)*moment(2*j+.5) for j in range(128))
    zeros = 2*fsum(cos(t*x)*(sin(a*t)/(a*t))**k for t in g)
    return sqrt(q)*(pole-arch-zeros)/(x*density(0,k))


def prime_powers(limit):
    table = {}
    flags = [True]*(limit+1)
    for p in range(2, limit+1):
        if not flags[p]:
            continue
        for multiple in range(2*p, limit+1, p):
            flags[multiple] = False
        v,r = p,1
        while v <= limit:
            table[v] = (p,r)
            v,r = v*p,r+1
    return table


def contributions(q, k, table):
    """Prime-side terms by origin. Outside the window every term vanishes."""
    for n in range(ceil(q*exp(-WIDTH)), floor(q*exp(WIDTH))+1):
        if n in table:
            p,r = table[n]
            val = sqrt(q/n)*log(p)/log(q)*density(log(n/q),k)/density(0,k)
            yield n,p,r,val


def tail_bound(q):
    """Analytic bound on omitted zero pairs for k=10, excluding table rounding."""
    T = 2000
    total = 10*.16*T*.251**10/9*(log(T)+1/9)
    return total*(q+1)/(log(q)*density(0,10))


def run(g):
    table = prime_powers(ceil(max(PROBES)*exp(WIDTH)))
    rows = []
    for k in ORDERS:
        for q in PROBES:
            seen = measure(q,k,g)
            parts = list(contributions(q,k,table))
            target = fsum(v for _,_,_,v in parts)
            center = fsum(v for n,_,_,v in parts if n==q)
            rows.append(dict(order=k,scale=q,from_zeros=seen,prime_side=target,
                             center=center,neighbors=target-center,
                             residual=seen-target,
                             tail_bound=tail_bound(q) if k==10 else None))
            if q <= 49 and target != center:
                raise ArithmeticError('Expected an isolated scale')
            if k == 10 and abs(seen-target) > tail_bound(q):
                raise ArithmeticError('Check input ordinates and implementation')
    return rows, list(contributions(1225,10,table))


def write_table(path,rows):
    with path.open('w',newline='',encoding='utf-8') as f:
        writer = csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:format(v,'.12g') if isinstance(v,float) else v
                             for k,v in row.items()})


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--zeros',type=Path,help='Path to the project zeros.csv')
    cli.add_argument('--write',action='store_true',help='Regenerate the two CSV files')
    args = cli.parse_args()
    path = args.zeros or next((d/'lattice/spectra/zeros.csv' for d in HERE.parents
                               if (d/'lattice/spectra/zeros.csv').is_file()),None)
    if not path:
        cli.error('Provide --zeros pointing to studies/lattice/spectra/zeros.csv')
    rows,parts = run(read_heights(path))
    for k in ORDERS:
        isolated = [r for r in rows if r['order']==k and r['scale'] <= 49]
        error = max(abs(r['residual']) for r in isolated)
        print(f'Order {k}, {len(isolated)} isolated probes, largest discrepancy {error:.3g}')
        if error > {8:6e-6,10:3e-7,12:7e-8}[k]:
            raise ArithmeticError('Isolated-probe regression')
    if len(parts)!=8 or any(n==1225 for n,_,_,_ in parts):
        raise ArithmeticError('Unexpected control terms')
    for row in rows:
        if row['order']==10 and row['scale'] in (5,7,11,25,35,49,1225):
            print(f"{row['scale']:>5}   zero {row['from_zeros']:.10f}   "
                  f"prime side {row['prime_side']:.10f}   "
                  f"tail bound {row['tail_bound']:.3g}")
    if args.write:
        write_table(HERE/'probes.csv',rows)
        write_table(HERE/'neighbors.csv',[dict(n=n,prime=p,exponent=r,contribution=v)
                                          for n,p,r,v in parts])


if __name__=='__main__':
    main()

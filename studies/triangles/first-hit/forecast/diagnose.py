"""Exploratory checks of simulation precision and placement of completed rows."""
from collections import Counter
from decimal import Decimal as D, getcontext
from math import prod, log, sqrt
from pathlib import Path

import numpy as np


def precision():
    counts = np.loadtxt("stages.txt",dtype=np.int64)[:,1:].sum(axis=0)
    ref = [1+log((32-i)/(16+i)) for i in range(9)]
    s = np.array([(v/ref[0])**10 for v in ref])
    p = np.append(-np.diff(s),s[-1])
    e = p*counts[0]
    actual = np.append(-np.diff(counts),counts[-1])
    cutoff = (((actual-e)**2)/e).sum()
    rng = np.random.default_rng(20270101234230)
    qty = 0
    runs = 4000000
    for _ in range(runs//100000):
        sample = rng.multinomial(counts[0],p,size=100000)
        qty += int(np.count_nonzero((((sample-e)**2)/e).sum(axis=1)>=cutoff))
    estimate = qty/runs
    print('separate Monte Carlo precision check, replicates, exceedances, probability, simulation SE')
    print(runs,qty,f'{estimate:.8f}',f'{sqrt(estimate*(1-estimate)/runs):.8f}')


def placement(capacities,k):
    # Coverage moments when k of the pooled rows are sampled without replacement.
    getcontext().prec = 60
    n = sum(capacities)
    events = Counter(capacities)
    no = [D(1)]
    for i in range(2*max(events)):
        no.append(no[-1]*max(n-i-k,0)/D(n-i))
    mean = sum(c*(1-no[a]) for a,c in events.items())
    var = sum(c*no[a]*(1-no[a]) for a,c in events.items())
    var += sum(c*(d-int(a==b))*(no[a+b]-no[a]*no[b])
               for a,c in events.items() for b,d in events.items())
    same = sum(a*(a-1) for a in capacities)
    trip = sum(a*(a-1)*(a-2) for a in capacities)
    def p(t):
        return D(prod(range(k-t+1,k+1)))/D(prod(range(n-t+1,n+1)))
    mu = same*p(2)
    second = (same**2-4*trip-2*same)*p(4)+4*trip*p(3)+2*mu
    return mean,var,mu,second-mu**2


def check_small():
    from itertools import combinations
    for caps in ([4,2,1,1],[2,2,1],[3,3,1,2,1]):
        ids = [i for i,a in enumerate(caps) for _ in range(a)]
        for k in range(len(ids)+1):
            groups = [Counter(entries) for entries in combinations(ids,k)]
            moments = placement(caps,k)
            for i,data in enumerate(([len(g) for g in groups],
                                      [sum(x*(x-1) for x in g.values()) for g in groups])):
                mean = D(sum(data))/len(data)
                var = sum((D(x)-mean)**2 for x in data)/len(data)
                assert abs(moments[2*i]-mean)+abs(moments[2*i+1]-var)<D('1e-50')


def compare():
    q = (D(1)+D(2).ln())**-10
    print('sample scales initial hits E_hits covered E_covered E_covered_given_hits SD_cond pairs E_pairs_cond SD_pairs_cond')
    seen = set()
    for name,path,col in [('columns','../columns/counts.txt',2),('halves','../halves/counts.txt',4),
                          ('successive','../successive/counts.txt',4),('forecast','stages.txt',9)]:
        rows = [list(map(int,row.split())) for row in Path(path).read_text().splitlines()]
        a = [v[1] for v in rows]
        xs = [v[col] for v in rows]
        for row in rows:
            assert row[0] not in seen
            seen.add(row[0])
        k = sum(xs)
        covered = sum(x>0 for x in xs)
        pairs = sum(x*(x-1) for x in xs)
        pred = sum(1-(1-q)**c for c in a)
        mu,var,mu2,var2 = placement(a,k)
        print(name,len(rows),sum(a),k,f'{sum(a)*q:.6f}',covered,f'{pred:.6f}',
              f'{mu:.6f}',f'{var.sqrt():.6f}',pairs,f'{mu2:.6f}',f'{var2.sqrt():.6f}')


if __name__=='__main__':
    assert __debug__
    check_small()
    compare()
    precision()

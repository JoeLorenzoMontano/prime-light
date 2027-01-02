"""Signed coverage attribution. Run in the directory with stages.txt and flags.txt."""
from collections import Counter
from math import fsum, log, prod
from pathlib import Path

import numpy as np


def read_table(name, width):
    rows = [list(map(int, line.split())) for line in Path(name).read_text().splitlines()]
    assert rows and all(len(row)==width and min(row)>=0 for row in rows)
    return rows


def run():
    stages = read_table("stages.txt", 10)
    flags = read_table("flags.txt", 11)
    scales = len(stages)
    assert len(flags) == 8 and len({h for h,*_ in stages}) == scales
    assert all(all(x>=y for x,y in zip(row[1:],row[2:])) for row in stages)
    maximum = max(row[1] for row in stages)
    # These integrands have degree at most n-1 for a scale with n entering
    # rows. Gaussian quadrature integrates those polynomials in exact arithmetic.
    nodes, weights = np.polynomial.legendre.leggauss(max(1, (maximum+1)//2))
    nodes = (1+nodes)/2
    weights = weights/2
    ref = [(1+log((32-i)/(16+i)))**10 for i in range(9)]
    by_stage = []
    print("Coverage forecast minus observed, in percentage points")
    print("stage rates within_row between_rows total")
    for i,(j,*f) in enumerate(flags):
        assert j==i+1
        transitions = Counter((row[i+1],row[i+2]) for row in stages)
        n0 = sum(n*b for (n,y),b in transitions.items())
        n1 = sum(y*b for (n,y),b in transitions.items())
        assert n0>0 and max(f)<=n0-n1<=sum(f)
        p = ref[i+1]/ref[i]
        observed_product = prod(1-x/n0 for x in f)
        u = 1/ref[i+1]
        z = 1-u*p
        A = (1-nodes)*z + nodes*(1-u)
        B = (1-nodes)*z + nodes
        sums = []
        for (n,y),mult in transitions.items():
            power = A**y * B**(n-y)
            s_live = y * float(weights @ (power/A))
            s_dead = (n-y) * float(weights @ (power/B))
            actual = (1-u)**y - z**n
            integral = u*(p*s_dead - (1-p)*s_live)
            assert abs(actual-integral)<1.e-10
            sums.append((mult*s_live, mult*s_dead, mult*actual))
        live,dead,total = [fsum(col) for col in zip(*sums)]
        exposure = u*(live+dead)
        rate = (p-observed_product)*exposure
        within = (observed_product-n1/n0)*exposure
        between = u*((n1/n0)*dead - (1-n1/n0)*live)
        assert abs(rate+within+between-total)<1.e-9*scales
        parts = [x*100/scales for x in (rate,within,between,total)]
        by_stage.append(parts)
        print(j, *(f"{x:.8f}" for x in parts))
    all_parts = list(map(fsum, zip(*by_stage)))
    gap = fsum((row[-1]==0)-(1-1/ref[0])**row[1] for row in stages)*100/scales
    assert abs(all_parts[-1]-gap)<1.e-9
    assert abs(fsum(all_parts[:3])-gap)<1.e-8
    print("sum", *(f"{x:.8f}" for x in all_parts))


if __name__ == "__main__":
    assert __debug__
    run()

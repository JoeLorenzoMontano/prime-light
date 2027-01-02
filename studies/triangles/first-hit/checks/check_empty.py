"""Check finite integer and generating function bounds. No external imports."""
from collections import Counter
from itertools import combinations_with_replacement
from math import exp
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check(xs, a, b, n):
    assert a > 0 and b > 0 and n >= 1 and a <= b*(n+1)
    w = len(xs)
    c = Counter(xs)
    last = max(n+1, max(xs))
    tail = [sum(v for x,v in c.items() if x >= j) for j in range(last+1)]
    F = sum(x*(x-1) for x in xs)
    q = max(0, b*b*F - a*a*w)
    dif = [b*sum(x*v for x,v in c.items() if x > j)-a*tail[j] for j in range(last+1)]
    e = max(0, -min(dif[:n+1]))
    d = min(a,b)
    B = q+(a+b*n)*e+a*b*tail[n+1]
    assert a*dif[0] + b*sum(dif[1:]) == b*b*F-a*a*w
    assert sum(max(0,-x) for x in dif[n+1:]) <= a*tail[n+1]
    assert (n+1)*n*tail[n+1] <= F
    V = E = 1
    p = Z = 0
    for j in range(1,n+1):
        assert d*abs(b*j*c[j]-a*c[j-1]) <= B
        p = V+a*p
        Z = b*j*Z+p
        V = b*j*V
        E = b*j*E+a**j
        assert d*abs(V*c[j]-a**j*c[0]) <= B*p
        assert d*abs(V*sum(c[k] for k in range(j+1))-E*c[0]) <= B*Z
    assert -B*Z <= d*(V*w-E*c[0]) <= B*Z+d*V*tail[n+1]

    # Only the real-valued bounds below use floating point.
    s = a/b
    d0 = max(0,-dif[0])/(b*w)
    other = sum(max(0,-v) for v in dif[1:n+1])/(b*w)
    excess = q/(b*b*w)
    tau = tail[n+1]/w
    H = d0+other/s+tau
    A = (1-exp(-s))/s**2
    delta = c[0]/w-exp(-s)
    lower = -A*excess-H
    upper = (1/s-A)*excess+H
    assert lower-1e-12 <= delta <= upper+1e-12
    prob = exp(-s)
    tv = 0
    for j in range(last+1):
        if j:
            prob *= s/j
        tv += max(0,c[j]/w-prob)
    tv_bound = max(1,1/s)*(excess+2*s*H)
    assert tv <= tv_bound+1e-12
    return (c[0]/w, exp(-s), delta, lower, upper, d0, other/s, tau, excess, tv, tv_bound)


if __name__ == "__main__":
    assert __debug__
    cases = 0
    for w in range(1,6):
        for xs in combinations_with_replacement(range(7),w):
            for a,b in [(1,3),(1,1),(2,1),(9,4),(5,1)]:
                for n in range(1,7):
                    if a <= b*(n+1):
                        check(xs,a,b,n)
                        cases += 1
    print("synthetic cases",cases)
    counts = []
    for j in (18,19):
        for line in (ROOT/'third'/f'lists{j}.txt').read_text().splitlines()[1:]:
            fields = list(map(int,line.split()))
            assert len(fields) == 26+3*fields[2]
            counts.append(fields[2])
    assert len(counts) == 3072 and sum(counts) == 6821 and counts.count(0) == 331
    print("archived counts", sorted(Counter(counts).items()))
    print("illustrative s=9/4, varying threshold n")
    print("n empty reference signed_error lower upper mean_shortfall other_cost tail pair_excess TV TV_bound")
    for n in (2,3,4,5,6,8,10):
        print(n, *(f"{v:.7f}" for v in check(counts,9,4,n)))

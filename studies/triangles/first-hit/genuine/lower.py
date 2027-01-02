"""Exploratory lower confidence calculation under uniform sampling without replacement.

Each of the three functionals uses the same eight-bet mixture and a threshold
of 300. Integer comparisons certify the largest accepted grid bound.
"""
from collections import Counter
from math import prod
from extract import read

GRID = 1000


def passes(hist, t):
    # Candidate upper null mean t/GRID. Common denominator for the eight bets.
    n = sum(hist.values())
    num = sum(prod(((256-w)*t + w*x*GRID)**count for x,count in hist.items())
              for w in (1,2,4,8,16,32,64,128))
    return num >= 8*300*(256*t)**n


def lower(vals):
    hist = Counter(vals)
    lo,hi = 0,max(vals)*GRID+1
    while lo+1 < hi:
        t = (lo+hi)//2
        if passes(hist,t):
            lo = t
        else:
            hi = t
    assert lo > 0 and passes(hist,lo) and not passes(hist,lo+1)
    return lo


if __name__ == "__main__":
    assert __debug__
    _,x,_ = read()
    for label,values in (("mean",x),("ordered pairs",[v*(v-1) for v in x]),
                         ("coverage",[int(v>0) for v in x])):
        print(label,lower(values),"/",GRID)

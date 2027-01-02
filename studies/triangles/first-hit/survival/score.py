"""Predeclared finite-shell lower confidence bounds and secondary checks."""
from math import exp, log, sqrt
from pathlib import Path
from scipy.stats import binom
from plan import N, sample


def read(path):
    with open(path) as f:
        return [list(map(int, line.split())) for line in f]


def main():
    assert __debug__
    steps = sample()
    rows, starts = read("stages.txt"), read("witnesses.txt")
    assert len(rows) == len(starts) == len(steps) == N
    assert len({h for h, c, d in steps}) == N
    for step, row, (c, d, *ab) in zip(steps, rows, starts):
        assert (row[0], c, d) == step
        assert len(row) == 10 and row[1:] == sorted(row[1:], reverse=True)
        assert len(ab) == 2*row[-1] and len(set(zip(ab[::2], ab[1::2]))) == row[-1]
    for name in ["forecast", "placement"]:
        earlier = {row[0] for row in read(Path("..") / name / "stages.txt")}
        print(name, "overlap", len(earlier & {row[0] for row in rows}))
    x = [row[-1] for row in rows]
    print("stages", *[sum(col) for col in list(zip(*rows))[1:]])
    occ = sum(n > 0 for n in x)
    pairs = sum(n*(n-1) for n in x)
    print("steps hits ordered_pairs occupied", N, sum(x), pairs, occ)
    print("sample mean factorial2 coverage", sum(x)/N, pairs/N, occ/N)
    d = sqrt(log(200)/(2*N))
    for b in (3, 1):
        capped = sum(min(n, b) for n in x)
        print("cap", b, "sum", capped, "mean", capped/N, "99% joint lower", f"{capped/N-b*d:.9f}")
    a = sum(row[1] for row in rows)
    p = (1+log(2))**-10
    print("reference hits, inclusive upper tail", f"{a*p:.6f}", f"{binom.sf(sum(x)-1,a,p):.8g}")
    print("independent rows reference ordered_pairs occupied",
          f"{sum(row[1]*(row[1]-1)*p*p for row in rows):.6f}",
          f"{sum(1-(1-p)**row[1] for row in rows):.6f}")
    print("at observed hit rate, uniform assignment without replacement")
    print("ordered_pairs occupied",
          f"{sum(row[1]*(row[1]-1) for row in rows)*sum(x)*(sum(x)-1)/(a*(a-1)):.6f}",
          f"{sum(1-exp(binomlog(a, row[1], sum(x))) for row in rows):.6f}")


def binomlog(a, k, h):
    return sum(log(1-h/(a-i)) for i in range(k))


if __name__ == "__main__":
    main()

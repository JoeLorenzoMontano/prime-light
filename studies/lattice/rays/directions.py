"""Exact coefficients from lattice directions. No prime or zero inputs."""
from pathlib import Path
from fractions import Fraction
import csv

LIMIT = 1000
CSV = Path(__file__).with_name("directions.csv")


def visible():
    """Enumerate 0 < y/x <= 1 by mediants of adjacent fractions."""
    full = [0] * (LIMIT + 1)
    upper = full.copy()
    full[1] = upper[1] = 1  # Include the right endpoint 1/1.
    stack = [(0, 1, 1, 1)]
    while stack:
        a, b, c, d = stack.pop()
        y, x = a + c, b + d
        if x > LIMIT:
            continue  # Both child denominators will be even larger.
        assert b*c - a*d == 1
        full[x] += 1
        upper[x] += int(2*y > x)
        stack.extend(((a, b, y, x), (y, x, c, d)))
    return full, upper


def dlog(values):
    """Formal log of 1+A using exact Dirichlet convolution, truncated at LIMIT."""
    assert values[1] == 1
    a = list(values)
    a[1] = 0
    power = a
    result = [Fraction(0)] * len(a)
    j = 1
    while (1 << j) <= LIMIT:
        nxt = [0] * len(a)
        for i in range(2, LIMIT + 1):
            if power[i]:
                result[i] += Fraction((-1)**(j+1) * power[i], j)
                for k in range(2, LIMIT//i + 1):
                    nxt[i*k] += power[i] * a[k]
        j += 1
        power = nxt
    return result


def rows():
    v, u = visible()
    all_full = list(range(LIMIT + 1))
    all_upper = [(n + 1)//2 for n in all_full]
    lv, lu = dlog(v), dlog(u)
    lf, lh = dlog(all_full), dlog(all_upper)
    for n in range(2, LIMIT + 1):
        yield dict(n=n, visible=v[n], visible_upper=u[n], log_visible=lv[n],
                   score=lv[n]/(n-1), full_difference=lf[n]-lv[n],
                   upper_difference=lh[n]-lu[n], upper_alone=lu[n]/(n-1))


if __name__ == "__main__":
    data = list(rows())
    with CSV.open("w", newline="", encoding="utf8") as f:
        writer = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(data)
    print("Saved", len(data), "rows in", CSV.name)

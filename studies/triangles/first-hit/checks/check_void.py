"""Integer and rational bounds for the void note. Run with Python 3.10 or newer."""
from fractions import Fraction as F
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def exp_lower(x, terms=80):
    assert x >= 0
    return sum(x**j / factorial(j) for j in range(terms + 1))


def tail_bound(t, m, u):
    # Upper bound for the integral series, then invert a lower bound for exp.
    assert 0 < t <= 1
    integral = sum(t**j / (j * factorial(j)) for j in range(1, 26))
    integral += F(2, factorial(26))
    return 1 / exp_lower(t * u - m * integral)


eta = [F(0)] + [F(1, 10**11)] * 11 + [F(2, 10**8), F(5, 10**5), F(7, 10**5)]
for j in range(1, 14):
    t = F(7, 10) if j <= 12 else F(11, 20)
    p = tail_bound(t, 10 * j, 176)
    assert 5 * j * p / (1-p)**2 < eta[j]
    assert 1 / (1-p)**2 - 1 < eta[j]
p = tail_bound(F(9,20), 140, 179)
assert p / (1-p) < eta[14]
p = tail_bound(F(1), 10, 17)
assert 1 / (1-p) < F(1023, 1000)
print("Verified both sides through order 13 and the upper side at order 14.")

# Upper Riemann sums by fixed-point arithmetic with upward rounding.
grid, scale = 100, 10**16
end = 324 * grid
prev = [scale] * (end+1)
for m in range(1, 11):
    cur = [0] * (end+1)
    for i in range(grid*m+1, end+1):
        cur[i] = cur[i-1] + (m*prev[i-grid]+i-2)//(i-1)
    prev = cur
integral_bound = F(sum(prev), end * scale)
loss = F(1023, 1000) * 10 * integral_bound * factorial(14) / factorial(24) / (1-F(20,24)*F(10,9))
print("Upper bound for discarded starts divided by the mean parameter", float(loss))
assert loss < F(4, 10**5)
loss = F(4, 10**5)

# Starts of adjacent root pairs. Each row covers a half unit of the mean.
upper = [
    (1,3,5,7,9,11,13), (1,3,5,7,9,11,14), (1,3,5,7,9,11,14),
    (1,3,5,7,9,11,14), (1,3,5,7,9,12,15), (1,3,5,7,9,12,16),
    (1,3,5,7,10,13,17), (1,3,5,7,10,13,17), (1,3,5,8,11,14,18),
    (1,3,5,8,11,15,19), (1,3,6,8,11,15,20), (1,3,6,9,12,16,21),
    (1,4,6,9,13,16,21), (1,4,7,10,13,17,22), (2,4,7,10,14,18,23),
    (2,5,7,11,14,19,24), (2,5,8,11,15,19,25), (2,5,8,12,16,20,26),
]
lower = [
    (2,4,6,8,10,12), (2,4,6,8,10,13), (2,4,6,8,10,13),
    (2,4,6,8,10,14), (2,4,6,8,11,14), (2,4,6,8,11,15),
    (2,4,6,9,12,16), (2,4,6,9,12,16), (2,4,7,10,13,17),
    (2,4,7,10,14,18), (2,5,7,10,14,19), (2,5,8,11,15,20),
    (3,5,8,12,15,20), (3,6,9,12,16,21), (3,6,9,13,17,22),
]


def coefficients(pairs, below):
    assert min(pairs) >= 1 + int(below)
    roots = ([1] if below else []) + [x for a in pairs for x in (a, a+1)]
    vals = [F(prod(r-n for r in roots), prod(roots)) for n in range(len(roots)+1)]
    co = []
    while vals:
        co.append(vals[0] / factorial(len(co)))
        vals = [b-a for a,b in zip(vals, vals[1:])]
    assert len(co) == 15-int(below) and (below or co[-1] > 0)
    return co


def residual(b, coeff, below, gap):
    main = sum(c*b**j for j,c in enumerate(coeff))
    error = sum(eta[j]*abs(c)*b**j for j,c in enumerate(coeff))
    E = exp_lower(b, 42)
    assert 0 < b <= 9 and 0 <= gap < 1
    # The exponential tail at b is bounded by twice its first omitted term.
    diff = (1/E-main) if below else (main-1/(E+2*b**43/factorial(43)))
    assert diff >= 0
    return diff/(1-gap) + error + (0 if below else b*loss)


for below, table in ((False, upper), (True, lower)):
    coeffs = [coefficients(row, below) for row in table]
    checks = []
    step = F(1,100)
    for i in range(1,len(table)*50+1):
        b = i*step
        co = coeffs[(i-1)//50]
        checks.append(residual(b, co, below, step))
    print("Lower" if below else "Upper", "maximum absolute error bound", float(max(checks)))
    print("Through mean one", float(max(checks[:100])))
    assert max(checks) < F(885 if below else 896, 10**6)
    assert max(checks[:100]) < (F(1, 10**9) if below else F(41, 10**6))
    if not below:
        # The separate check_adaptive.py certifies this smaller loss at N=360.
        new_loss = F(104, 10**7)
        improved = [v-i*step*(loss-new_loss) for i,v in enumerate(checks[:100], 1)]
        assert max(improved) < F(11, 10**6)
    edge = F(len(table),2)
    tail = 1/exp_lower(edge)
    if not below:
        tail += residual(edge, coeffs[-1], below, 0)
    print("Beyond mean", float(edge), "absolute error bound", float(tail))
    assert tail < F(9,10000)

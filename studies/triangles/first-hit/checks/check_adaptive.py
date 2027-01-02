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


def certificate(N,g):
    C=10**18
    M=(N-37)*g-24
    Delta=2*N*g-M
    assert 14*M>10*Delta and g>=1
    V=range(M+1)
    # Bound the atanh series for log((i+1)/i) above on the grid of size 1/C.
    def ceildiv(a,b):return (a+b-1)//b
    w=[ceildiv(C*(12*i*(i+1)+1),6*i*(i+1)*(2*i+1)) if i>=g else 0 for i in V]
    def step(v):
        return [ceildiv(sum(x*y for x,y in zip(w[j:g-1:-1],v)),C) if j>=g else 0 for j in V]
    # continuation cost by one-factor children
    B=[C]*(M+1)
    for r in range(1,15):
        A=step([j*B[j] for j in V])
        B=[min(C,ceildiv(A[j],(r-1)*j-Delta)) if (r-1)*j>Delta else C for j in V]
    # total cost by ten-factor root
    A=[j*B[j] for j in V]
    for i in range(10): A=step(A)
    return F(1023,100)*F(A[M],C)*F(24*factorial(14),factorial(24)*(14*M-10*Delta))

p = tail_bound(F(1),10,17)
assert 1/(1-p) < F(1023,1000)
for N, ceiling in [(360,F(104,10**7)),(520,F(144,10**7))]:
    assert N-3 < F(995,1000)*N
    loss = certificate(N,3)
    print("N",N,"discard bound",float(loss))
    assert loss < ceiling

eta = [F(0)] + [F(1,10**12)]*17 + [F(2,10**10), F(3,10**7), F(4,10**7)]
for j in range(1,20):
    t=F(77,100) if j<=17 else (F(67,100) if j==18 else F(57,100))
    p=tail_bound(t,10*j,256)
    assert 5*j*p/(1-p)**2<eta[j]
    assert 1/(1-p)**2-1<eta[j]
p=tail_bound(F(48,100),200,258)
assert p/(1-p)<eta[20]
loss=F(144,10**7)
upper=[(1, 3, 5, 7, 9, 11, 13, 15, 17, 19),
       (1, 3, 5, 7, 9, 11, 13, 15, 17, 19),
       (1, 3, 5, 7, 9, 11, 13, 15, 17, 20),
       (1, 3, 5, 7, 9, 11, 13, 15, 17, 20),
       (1, 3, 5, 7, 9, 11, 13, 15, 18, 21),
       (1, 3, 5, 7, 9, 11, 13, 15, 18, 22),
       (1, 3, 5, 7, 9, 11, 13, 16, 19, 23),
       (1, 3, 5, 7, 9, 11, 13, 16, 19, 23),
       (1, 3, 5, 7, 9, 11, 14, 17, 20, 24),
       (1, 3, 5, 7, 9, 11, 14, 17, 21, 25),
       (1, 3, 5, 7, 9, 12, 14, 17, 21, 26),
       (1, 3, 5, 7, 9, 12, 15, 18, 22, 27),
       (1, 3, 5, 7, 10, 12, 15, 19, 22, 27),
       (1, 3, 5, 7, 10, 13, 16, 19, 23, 28),
       (1, 3, 5, 8, 10, 13, 16, 20, 24, 29),
       (1, 3, 5, 8, 11, 13, 17, 20, 25, 30),
       (1, 3, 6, 8, 11, 14, 17, 21, 25, 31),
       (1, 3, 6, 8, 11, 14, 18, 22, 26, 32),
       (1, 4, 6, 9, 12, 15, 18, 22, 27, 32),
       (1, 4, 6, 9, 12, 15, 19, 23, 28, 33),
       (2, 4, 7, 10, 13, 16, 20, 24, 28, 34),
       (2, 4, 7, 10, 13, 17, 20, 24, 29, 35)]
lower=[(2, 4, 6, 8, 10, 12, 14, 16, 18),
       (2, 4, 6, 8, 10, 12, 14, 16, 18),
       (2, 4, 6, 8, 10, 12, 14, 16, 19),
       (2, 4, 6, 8, 10, 12, 14, 16, 19),
       (2, 4, 6, 8, 10, 12, 14, 17, 20),
       (2, 4, 6, 8, 10, 12, 14, 17, 21),
       (2, 4, 6, 8, 10, 12, 15, 18, 22),
       (2, 4, 6, 8, 10, 12, 15, 18, 22),
       (2, 4, 6, 8, 10, 13, 16, 19, 23),
       (2, 4, 6, 8, 10, 13, 16, 20, 24),
       (2, 4, 6, 8, 11, 13, 16, 20, 25),
       (2, 4, 6, 8, 11, 14, 17, 21, 26),
       (2, 4, 6, 9, 11, 14, 18, 21, 26),
       (2, 4, 6, 9, 12, 15, 18, 22, 27),
       (2, 4, 7, 9, 12, 15, 19, 23, 28),
       (2, 4, 7, 10, 12, 16, 19, 24, 29),
       (2, 5, 7, 10, 13, 16, 20, 24, 30),
       (2, 5, 7, 10, 13, 17, 21, 25, 31)]

def coefficients(pairs, below):
    assert min(pairs) >= 1 + int(below)
    roots = ([1] if below else []) + [x for a in pairs for x in (a, a+1)]
    vals = [F(prod(r-n for r in roots), prod(roots)) for n in range(len(roots)+1)]
    co = []
    while vals:
        co.append(vals[0] / factorial(len(co)))
        vals = [b-a for a,b in zip(vals, vals[1:])]
    assert len(co) == 21-int(below) and (below or co[-1] > 0)
    return co


def residual(b, coeff, below, gap):
    main = sum(c*b**j for j,c in enumerate(coeff))
    error = sum(eta[j]*abs(c)*b**j for j,c in enumerate(coeff))
    E = exp_lower(b, 42)
    assert 0 < b <= 11 and 0 <= gap < 1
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
    assert max(checks) < F(60 if below else 180, 10**6)
    assert max(checks[:100]) < (F(2, 10**12) if below else F(15, 10**6))
    edge = F(len(table),2)
    tail = 1/exp_lower(edge)
    if not below:
        tail += residual(edge, coeffs[-1], below, 0)
    print("Beyond mean", float(edge), "absolute error bound", float(tail))
    assert tail < F(2,10000)

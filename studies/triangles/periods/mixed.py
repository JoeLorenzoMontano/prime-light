"""Certify the Schur test on the base 81 classes with exact rationals."""
from collections import Counter
from fractions import Fraction as F


def cell(x):
    r = 4 - x*x
    if x % 3 == 0:
        return 0
    if r % 9:
        return 1
    if r % 27 == 18:
        return 2
    if r % 27 == 9:
        return 3
    if r % 81 == 0:
        return 4
    return 5


def verify():
    m = 81
    indices = range(m)
    w = Counter((x*x+y*y) % m for x in indices for y in indices)
    u = [(1, 2, 4, 7, 8, 165)[cell(x)] for x in indices]
    v = [1 if cell(x) in (0, 2, 4) else -1 for x in indices]
    rho = [[F(9*w[(4-x*x-y*y) % m], 8*m*m) for y in indices] for x in indices]
    d = [sum(row) for row in rho]
    mean = sum(d[i]*v[i] for i in indices)/m
    assert mean == -F(50, 243)
    slack = []
    for i, row in enumerate(rho):
        D = v[i]*(12*sum(row[j]*v[j] for j in indices)-16*d[i]*mean)
        Ru = sum(row[j]*u[j] for j in indices)
        # At S the lift adds (12 - 16*mean)*delta to D and delta to Ru.
        # Use a bound valid at both endpoints of |delta| <= 1/24.
        loss = abs((12-16*mean)*u[i]-F(4, 7))/24 if cell(i) == 4 else 0
        slack.append(D*u[i]-F(4, 7)*Ru-loss)
    assert min(slack) == F(424, 1701) and min(slack) > 0
    print('Minimum Schur slack over all lifts, lower bound:', min(slack))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O.')
    verify()

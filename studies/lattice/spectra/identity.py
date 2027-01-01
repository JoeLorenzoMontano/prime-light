"""Check raw lattice counts against Dirichlet products for 1 <= n <= 10,000.

Run with python -B identity.py. Only NumPy and the standard library are needed.
These finite checks use integer squared lengths before area normalization.
They do not use spectral samples or certify completeness of the zero lists.
"""
import ast
from math import isqrt
from pathlib import Path

import numpy as np


N = 10_000


def forms(filename, name):
    """Read the integer form literals without importing the SciPy sweep code."""
    source = Path(__file__).with_name(filename).read_text(encoding="utf-8")
    for stmt in ast.parse(source).body:
        if isinstance(stmt, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == name for t in stmt.targets
        ):
            return {
                ast.literal_eval(k): ast.literal_eval(v)
                for k, v in zip(stmt.value.keys, stmt.value.values)
                if ast.literal_eval(k) != "stretch"  # nonintegral control
            }
    raise ValueError(f"Missing {name} in {filename}")


def counts(form, discriminant):
    """Count all ordered, signed representations, excluding the origin."""
    a, b, c = form
    if b*b - 4*a*c != discriminant or discriminant >= 0 or a <= 0:
        raise ValueError(f"Invalid form {form} for D={discriminant}")
    # 4c Q = (2cy + bx)^2 + |D| x^2. Swap a,c and x,y for the y bound.
    u = isqrt(4*c*N // -discriminant)
    v = isqrt(4*a*N // -discriminant)
    x, y = np.ogrid[-u:u+1, -v:v+1]
    q = a*x*x + b*x*y + c*y*y
    return np.bincount(q[(q > 0) & (q <= N)], minlength=N+1)


def characters():
    """Quadratic characters from periodic residue tables and their products."""
    n = np.arange(N+1)
    chi = {1: (n > 0).astype(np.int64)}
    for d, table in {
        -3: [0, 1, -1],
        -4: [0, 1, 0, -1],
         5: [0, 1, -1, -1, 1],
        -7: [0, 1, 1, -1, 1, -1, -1],
         8: [0, 1, 0, -1, 0, -1, 0, 1],
    }.items():
        chi[d] = np.array(table, dtype=np.int64)[n % len(table)]
    # For -8 and 24 the product has the same values after removing a square
    # factor of 4 from the discriminant, including zero on even arguments.
    chi[-8] = chi[-4] * chi[8]
    chi[12] = chi[-4] * chi[-3]
    chi[24] = chi[12] * chi[8]
    for d, e in [(-3, 5), (-4, 5), (-3, 8), (-7, 12), (-7, 24)]:
        chi[d*e] = chi[d] * chi[e]
    return chi


def product(a, b):
    """Dirichlet convolution. A term at d times a term at k contributes at dk."""
    out = np.zeros(N+1, dtype=np.int64)
    for d in np.flatnonzero(a[1:]) + 1:
        out[d::d] += a[d] * b[1:N//d+1]
    return out


def check(label, left, right):
    mismatch = np.flatnonzero(left != right)
    if mismatch.size:
        n = mismatch[0]
        raise AssertionError(f"{label} at n={n}: {left[n]} != {right[n]}")
    print(f"PASS  {label}")


def main():
    base = forms("geometry.py", "FORMS")
    pair = forms("challenge.py", "PAIR")
    extra = forms("extend.py", "EXTRA")
    families = {
        -4: [base["square"]],
        -3: [base["triangle"]],
        -20: [base["rect"], base["shear"]],
        -15: [pair["first15"], pair["second15"]],
        **{-d: values for d, values in extra.items()},
    }
    # Each tuple gives D, signs in form order, multiplier, d, e.
    # chi_1 is the constant character on positive integers (the zeta factor).
    cases = [
        (-4,   "+",    4,  1,   -4),
        (-3,   "+",    6,  1,   -3),
        (-20,  "++",   2,  1,  -20),
        (-20,  "+-",   2, -4,    5),
        (-15,  "++",   2,  1,  -15),
        (-15,  "+-",   2, -3,    5),
        (-7,   "+",    2,  1,   -7),
        (-8,   "+",    2,  1,   -8),
        (-24,  "++",   2,  1,  -24),
        (-24,  "+-",   2, -3,    8),
        (-84,  "++++", 2,  1,  -84),
        (-84,  "++--", 2, -7,   12),
        (-168, "++++", 2,  1, -168),
        (-168, "++--", 2, -7,   24),
    ]
    chi = characters()
    rows = {D: np.stack([counts(q, D) for q in qs]) for D, qs in families.items()}
    raw = {}
    for D, signs, scale, d, e in cases:
        weights = np.array([{"+": 1, "-": -1}[s] for s in signs])
        raw[D, signs] = weights @ rows[D]
        label = f"D={D:4d} {signs:4s} = {scale} (chi_{d} * chi_{e})"
        check(label, raw[D, signs], scale * product(chi[d], chi[e]))

    check("3 S * (15 difference) = 2 T * (20 difference)",
          3 * product(raw[-4, "+"], raw[-15, "+-"]),
          2 * product(raw[-3, "+"], raw[-20, "+-"]))
    print(f"{len(cases)+1} identities checked at every n from 1 to {N:,}.")


if __name__ == "__main__":
    main()

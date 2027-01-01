"""Sharp rollover moduli for two prime-pattern measurements. No dependencies."""
from itertools import product
from math import gcd
from unique import CASES, prime, totals

# Modulus, progression start, competing binary word. One pair can cover divisors.
WITNESSES = {
    13: [
        (10, 7733, '01110011010101111101100110111111000'),
        (11, 111569, '10011110101111111011100110111011101'),
        (12, 107, '11101011010110110001111101110111100'),
        (13, 29419, '01100100101011101100101001101110100'),
        (14, 29239, '01001110101101111111101101101111111'),
        (15, 7733, '01110011010101111101100110111111000'),
        (16, 2591, '10101001011101110011011011011111001'),
        (18, 13489, '00111100110011001110001110001010110'),
    ],
    7: [
        (5, 38657, '1100101001101100101011101101'),
        (6, 2813, '0001000100111101010111111011'),
        (8, 3121, '1111110110010011011110111110'),
    ],
}


def verify(w, L, modulus):
    # A binary difference is in {-1,0,1}. Its next value is forced modulo M.
    d = len(w)-1
    assert w[-1]==1 and modulus >= 3
    survived = examined = 0
    for prefix in product((-1,0,1), repeat=d):
        if not any(prefix):
            continue
        examined += 1
        u = list(prefix)
        while len(u)<L:
            residue = -sum(v*h for v,h in zip(u[-d:], w[:-1])) % modulus
            if residue == modulus-1:
                residue = -1
            if residue not in (-1,0,1):
                break
            u.append(residue)
        if len(u)==L:
            survived += 1
            assert all(1 in u[r::7] for r in range(7)), u
            # A stronger check for these lengths. Every survivor is also
            # invisible before taking remainders, even for non-prime inputs.
            assert not any(totals(u,w))
    assert examined==3**d-1
    assert survived==(74 if len(w)==13 else 24)
    failures=set()
    for k,a,bits in WITNESSES[len(w)]:
        assert a>7 and gcd(a,60)==1 and len(bits)==L and set(bits)=={'0','1'}
        x=[int(prime(a+60*j)) for j in range(L)]
        y=list(map(int,bits))
        s,t=totals(x,w),totals(y,w)
        assert x!=y and s!=t and all((p-q)%k==0 for p,q in zip(s,t))
        failures.update(i for i in range(1,k+1) if k%i==0)
    assert set(range(1,modulus)) <= failures and modulus+1 in failures
    print(f'{len(w)} weights, {examined:,} nonzero prefixes, {survived} survivors, '
          f'minimum universal rollover {modulus}, failure at {modulus+1} verified.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Do not disable assertions')
    verify(CASES[0][0],35,17)
    verify(CASES[1][0],28,7)

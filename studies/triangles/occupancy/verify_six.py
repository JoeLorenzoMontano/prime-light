"""Verify six consecutive ordinary primes on a shortest vertical grid line.

Run with Python 3.9+ and its standard library. Fixed certificates, no search.
Each row gives n, a Lucas witness, and the prime factors of n-1 with repeats.
We check smaller rows first. For each prime divisor d of n the witness has
order exactly n-1 modulo d, so n-1 divides d-1. Thus d = n and n is prime.
"""

from math import gcd, isqrt, prod

A = 1_035_591_569_467
CERTIFICATES = {
    294179601269: (2, (2, 2, 7, 7, 7, 43, 233, 21401)),
    1072449898751124286664101: (2, (2, 2, 3, 5, 5, 23, 137, 3856513, 294179601269)),
    9348032717: (2, (2, 2, 11, 5431, 39119)),
    1072449898751124286664137: (5, (2, 2, 2, 3, 17, 307, 15161, 60413, 9348032717)),
    5608716257: (3, (2, 2, 2, 2, 2, 11, 13, 653, 1877)),
    33652297543: (3, (2, 3, 5608716257)),
    90995812556273: (3, (2, 2, 2, 2, 13, 13, 33652297543)),
    1072449898751124286664197: (5, (2, 2, 3, 37, 26544383, 90995812556273)),
    58695037465390163: (2, (2, 71, 313, 23087, 57200681)),
    1072449898751124286664281: (11, (2, 2, 2, 3, 5, 43, 3541, 58695037465390163)),
    2117407764688561: (23, (2, 2, 2, 2, 3, 3, 3, 5, 70589, 13887169)),
    1072449898751124286664389: (2, (2, 2, 3, 13, 3246743, 2117407764688561)),
    282067441: (7, (2, 2, 2, 2, 3, 5, 509, 2309)),
    13539237169: (7, (2, 2, 2, 2, 3, 282067441)),
    1982933767382450053: (2, (2, 2, 3, 19, 642361, 13539237169)),
    1072449898751124286664521: (21, (2, 2, 2, 3, 5, 4507, 1982933767382450053)),
}


def require(test, message):
    if not test:
        raise ValueError(message)


def verify():
    proved = set()
    for n, (witness, factors) in CERTIFICATES.items():
        require(n >= 3 and 1 < witness < n, f"Bad Lucas row for {n}")
        require(prod(factors) == n - 1, f"Wrong product for {n}")
        require(pow(witness, n - 1, n) == 1, f"Bad power for {n}")
        for q in set(factors):
            if q not in proved:
                require(2 <= q < 10**8, f"Missing subcertificate for {q}")
                require(all(q % d for d in range(2, isqrt(q) + 1)),
                        f"Composite leaf {q}")
                proved.add(q)
            require(gcd(pow(witness, (n - 1) // q, n) - 1, n) == 1,
                    f"Order test failed for {n} at {q}")
        proved.add(n)

    # The points have integer coordinates (A, 2j), with vertical scale sqrt(3).
    primes = [A*A + 12*j*j for j in range(1, 7)]
    require(A % 3 == 1 and A % 2 == 1, "Wrong grid class")
    require(all(p in proved for p in primes), "Missing prime proof")
    gaps = [q - p for p, q in zip(primes, primes[1:])]
    require(gaps == [36, 60, 84, 108, 132], "Unexpected gaps")
    require([p % 42 for p in primes] == [19, 13, 31, 31, 13, 19],
            "Unexpected residues")

    # Test all intervening integers, including those outside the grid class.
    even = odd = 0
    for m in range(primes[0], primes[-1] + 1):
        if m in primes:
            continue
        if m % 2 == 0:
            require(m > 2, "Even prime")
            even += 1
        else:
            require(pow(2, m - 1, m) != 1, f"No Fermat witness for {m}")
            odd += 1
    require((even, odd) == (210, 205), "Unexpected composite counts")
    print("Six consecutive ordinary primes verified", *primes, sep="\n")
    print("Gaps", gaps, "span", sum(gaps))
    print(f"All 415 others are composite ({even} even, {odd} fail Fermat base 2).")


if __name__ == "__main__":
    verify()

# Simulation plan • 31 December 2026

Set before running the displacement sweep locally. This is an exploratory calculation, with no public preregistration or claim of blinded primality labels.

* Build coefficients with the half-integer ring and coherent product of four sensor fields. No prime or zero table as input. Use all odd n from 3 through 1,000,001. Also score the part above 78,000, the earlier simulated wave limit.
* Compare four coincident sensors with four balanced positions at identical RMS distance. Use maximum normalized radius R = 0, 0.5, 1, 1.5, 1.9, 2, 2.5, 3, 3.5 at the upper endpoint, with smaller R proportional to √n. The balanced squared ratios are roots of 24t⁴−96t³+96t²−32t+3.
* Use the same spherical mean F(R) times (n+1+√n/2) as the split in both arms. Count each kind of error against a separate sieve. Measure maximum and RMS angular deviation |C/σ−F| against independent divisor sums. Also evaluate the rigorous sixth-order lower / eighth-order upper midpoint at Rmax = 2.
* Check every wave classification from that last balanced run above 78,000 on residue classes coprime to 60 after folding into the project's 23 modulo-17 readings per block of 35. The folding is an optional downstream test.
* Report failures as well as successes. Distinguish bounds on exact coefficients, floating point checks and hardware unknowns.

## Follow-up after seeing the first sweep

Try to explain and extend the low drift with two layouts, mixed 8 to 5. Check their sphere moments with rational arithmetic. Compare all three layouts at Rmax = 2, 2.5, 3, 3.5, 3.7, 3.8 and 3.83 with the same spherical mean threshold. Also test the more demanding task of recovering σ by rounding C/F. The two-layout study is exploratory and uses the same integers. Report whether a uniform interpolation error bound would have guaranteed the decisions.

## Exploratory periodic phase check

The two fitted sign masks at 509² and 997² show repeated structure at powers of three. For a fresh test at prime-square inputs above the first sweep, fix d = 4m − (2k+1)². Compare positive phase for d congruent to 1 mod 3 alone, then also d congruent to 18 mod 27, then also 0 mod 81. Use every prime p in (1000,2000], m=p². Measure the first angle causing a false prime, scaled by √p, and the number of improvements relative to the period-three pattern. The generator takes m, never the factor p. This is a stress test on squares, not a way to predict the location of primes.

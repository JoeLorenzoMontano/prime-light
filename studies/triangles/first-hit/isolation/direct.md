# Independent full-box cross-check

From this directory, using the [job generator](plan.py) and GCC with 128-bit integer support, run

```sh
g++ -std=c++17 -O3 direct.cpp -o /tmp/check-isolation
python3 -B plan.py jobs | /tmp/check-isolation | cmp direct.txt -
```

The checker uses only the first four jobs. It reads the rest so the generator can finish. Peak storage is dominated by one scale's roughly 24 million 64-bit entries at cutoff 19.

[direct.cpp](direct.cpp) works on the original coordinates, with $1\le a\le R$ and $-R\le b\le R$. For each of 2, 3, 7, 13 and 19 it tests every residue pair by evaluating all ten norms. The Chinese remainder theorem combines the permitted pairs into residue classes modulo 10,374. Enumerating the lifts of these classes covers all starts for which none of those five primes divides any reading.

If a retained start is missed by those classes, some reading must equal 13 or 19. The other wheel primes are at most seven. For both possible values, the checker enumerates all signed solutions of $x^2+3y^2=p$ and solves $ma=x+3rd$ and $mb=y-rc$ in the box. It deduplicates these extra starts and retests them, permitting equality with a divisor.

It checks size, step exclusion and distinctness and tests all remaining prime divisors through each cutoff by ordinary integer remainder. A genuine start survives all three cutoffs. Among the final survivors, a base-two Fermat test rejects some composites quickly, then trial division through the square root certifies every positive result. The checker stores $2(a^2+3b^2)$ plus one bit for a genuine hit. After sorting each cutoff separately, it counts a start as isolated if neither neighbor has the same norm after removing that bit.

Each row in [direct.txt](direct.txt) gives the scale, cutoff, total surviving starts, isolated surviving starts, total genuine starts and isolated genuine starts.

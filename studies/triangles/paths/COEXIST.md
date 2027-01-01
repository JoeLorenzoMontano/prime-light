# How many routes can share a single starting edge?

[The total count](TOTAL.md) lets different routes use different starting pairs. Now require one common pair. A family passes together if at each prime a **single** starting edge avoids divisibility throughout every route in the family. The edge may still depend on the prime. Count distinct complete histories of exactly $L$ rounds, without choosing a pair after the last round.

**Theorem.** For $L\ge69$, at most $L+1$ routes pass together. There is exactly one family attaining this bound. It consists of all $L+1$ scale sequences formed by some sevens followed by fives, allowing either count to be zero, with the middle pair chosen at every transition.

For example, of 5,021 individually allowed routes at 1,000 rounds, at most 1,001 can coexist. The threshold 69 is sufficient. We have not tried to minimize it.

## Proof

Use $n$ to count pair choices between $n+1$ sevens, followed by $b=L-1-n$ fives. Keep the all-five route separate. By [the short-word calculation](TOTAL.md), when $n\le39$ we have $b\ge29$, and the only options are

* $n=0$, the empty word,
* $1\le n\le39$, any first digit $i$ followed by $n-1$ threes,
* $n=2$, the extra possibilities 11 and 55.

For $n\ge40$ we use [the long-word classification](ROUTES.md). When $b\ge2$ the five ordinary words starting with $i$ and continuing with threes are the only options. At $b=1$ there are at most seven. At $b=0$ the necessary template table gives at most 37.

Fix **one** linear coordinate at each of 13 and 19. For any family containing a sevenfold round, choose the common initial forbidden indices $y_{13},y_{19}$ supplied by the two local witnesses. Each index is shared by all members starting with seven. At modulus $p$, a sevenfold digit $d$ sends $y$ to $7(y-d)$ and drops residues 0 through 7. A switch to five sends $y$ to $5(y-3)$ and subsequent fives use $5(y-2)$, dropping 0 through 5. These maps are invertible on the ambient residue fields.

Three facts suffice. [coexist.py](coexist.py) verifies them by finite enumeration.

1. Two consecutive digits 3 at 13 require incoming state 10, which is fixed by digit 3. Five fivefold rounds after a seven at 19 require incoming sevenfold state 13, fixed by digit 3. Thus any ordinary word with $n\ge3$ and $b\ge5$ forces
   $$
   y_{13}=i+7,\qquad y_{19}=i+10.
   $$
   These are the inverse images of 10 and 13 under the first digit $i$. All ordinary words with $n\ge1$ and $b\ge5$ require $y_{19}=i+10$ even without the length condition at 13.
2. The extra words 11 and 55 with $b\ge5$ require $y_{19}=8$ and 18 respectively. At $n=0$ at least five fives require $y_{19}=13$. In particular there is at most one choice at each of $n=1,2$.
3. For each $i$, exactly **one** of the 35 passing 40-digit windows is compatible with the displayed pair of states. It is $i$ followed by 39 threes. The long-word table has no nonempty suffix for a constant middle digit 3. Consequently every word with $n\ge40$ starting from those states must be $i$ followed by threes.

Suppose the family contains a route with $n\ge3$ and $b\ge5$. It is ordinary by the classifications. Its two indices force all other routes of length $n'\ge40$ into the same first-digit pattern by fact 3. For $1\le n'\le39$, fact 1 forces the same first digit and fact 2 rules out both exceptions. Hence there is at most one route for each of the $L$ possible values of $n$, plus the all-five route. Equality requires $n=0$ as well, forcing $i=3$ by fact 2. This gives precisely the centered family.

Otherwise the only possibilities are the all-five route, at most one each at $n=0,1,2$, and long words with $b=0,1,2,3,4$. The total is at most $4+37+7+3\cdot5=63<L+1$.

The centered family passes together. At split primes above 7 take the common midpoint as zero modulo the prime, giving forbidden index $m/2$ for either scale $m$. At 7 the same midpoint works since all offsets after scaling are among $\pm1,\pm3,\pm5$ in doubled-midpoint coordinates. At the remaining primes use the common choices of [ROUTES.md](ROUTES.md). This proves the maximum and uniqueness.

## What the maximum means

For the original shortest edges the upper bound applies to actual prime runs. If a family includes two successive sevens, the small-start check in [routes.py](routes.py) forces the smaller parent above 919. All later required values are then also above 919. Every obstruction used here and in the route classification is checked at a prime at most 919. Without two sevens only the all-five route and the single-seven prefix can occur. Attainment on shortest edges remains open.

Under the [larger-edge criterion](DILATION.md), using Kai's theorem as stated there, the bound is attained with simultaneous prime values as large as desired. There is no collision of distinct fractions in the centered family since offsets are coprime to their denominators. The upper bound applies to families with all required primes and the step multiplier's prime norm arbitrarily large, by reduction modulo the small test primes. This result does not rule out exceptional realizations in that enlarged model involving small primes.

Run `python -B coexist.py` with Python 3.10 or later for the common-state checks. The script calls `windows()` from `routes.py`. The general classifications are checked separately by `routes.py` and `total.py`.

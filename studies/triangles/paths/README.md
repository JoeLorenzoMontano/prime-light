# Eighteen primes and a rule for which paths can work

[Try the experiment](../../../primepaths.html) · [Original shortest edges](../branches/README.md) · [Four-five search](../branches/four/extension/README.md) · [Lean checks](../lean/Eighteen.lean)

Start with two neighboring grid dots carrying prime values. Stretch their positions away from the origin by five. Check the four dots between the new endpoints and keep the middle pair. Doing this four times requires **18 prime values** including the two parents. The numbers need not be consecutive ordinary primes.

**We have three explicit examples with a longer step that skips no eligible point along its own line.** The globally shortest step remains a different problem. We also obtained a formula for how many routes avoid every fixed prime obstruction, an upper bound on how many can work together, and a weaker simultaneous result for the shortest step. These are research notes. We have no external peer review of the deductions or claim of historical priority.

**Follow-up.** [Choose the scale first](../bridge/README.md) covers all 2,556 eligible prime multipliers through 50,000, two deeper examples, two simultaneous primes with the horizontal step fixed, an almost-every-scale argument and a [proposed two-factor improvement](SWITCH.md) for the shortest step.

## An example anybody can check

The ordinary grid value is $N(A,B)=A^2+3B^2$. Choose midpoint $(a,b)=(343,679)$ and half-step $(-3d,c)=(-16920,7111)$. Compute

$$
n(M,k)=(Ma-3kd)^2+3(Mb+kc)^2.
$$

Use $k=-1,1$ initially and $k=-3,-1,1,3$ in subsequent rows. Every number in this table is prime.

| Stage | $M$ | Left outer | Left middle | Right middle | Right outer |
|---|---:|---:|---:|---:|---:|
| Parents | 1 | | 422,123,041 | 456,849,229 | |
| First | 5 | 3,718,941,157 | 388,689,193 | 562,320,133 | 4,239,833,977 |
| Second | 25 | 3,577,618,717 | 941,890,513 | 1,810,045,213 | 6,182,082,817 |
| Third | 125 | 20,880,270,517 | 21,717,161,113 | 26,057,934,613 | 33,902,591,017 |
| Fourth | 625 | 557,625,129,517 | 575,825,114,113 | 597,528,981,613 | 622,736,732,017 |

The squared step length is $12h$ where $h=c^2+3d^2=145,995,121$, also prime. The original rule requires $h=1$. The positions increase along a directed segment. Their values need not increase, since a long segment can pass closer to the origin. In particular the first new left middle value is smaller than both parents.

| Example | $a$ | $b$ | $c$ | $d$ | $h$ | Checks |
|---|---:|---:|---:|---:|---:|---|
| Long A | 343 | 679 | 7,111 | 5,640 | 145,995,121 | Python, JS and Lean |
| Long B | 133 | 21 | 40,832 | 4,639 | 1,731,813,187 | Python, JS and Lean |
| Long C | 77 | 301 | 4,031 | 46,058 | 6,380,267,053 | Python and JS |

For each of these, $\gcd(3d,c)=1$ and $c-d$ is odd. The only possible intermediate integer point on the step $(-6d,2c)$ is the halfway point. It changes the parity of $A+B$, so it is outside the original grid coset. This proves the no-skip property independently of the factorization of $h$.

[witness.py](witness.py) independently checks the coordinate formula, stretches the endpoints explicitly, and checks the parent recurrence $25p+5i(q-p-12h)+12hi^2$. It trial-divides all 54 example entries and checks distinctness within each example. [Eighteen.lean](../lean/Eighteen.lean) proves the divisor criterion and certifies A and B, including A's multiplier. Its finite computations use Lean's native evaluator. The analytic and route arguments below are outside that formalization.

## The original step

[An extended exhaustive search](../branches/four/extension/README.md) excludes four successive fives with smaller starting prime at most **22,500,000,000,000,000** under the original shortest-edge rules with distinct prime parents above seven. The extension increases the previous cutoff ninefold. A Python pass independently checked all 3,447,756 remaining composite witnesses after the small-divisor screens. Six direct scans checked sample strips of the compiled search. Completeness depends on the sieve implementation and the earlier square search.

We found another [certified 14-prime run](../branches/four/extension/certificate.py) starting at 9,509,457,761,628,793 and 9,509,458,410,315,013. Every value at its fourth round avoids all prime factors through 997. All four are composite.

## The three questions fit together

1. **Can we make primes appear together?** With the original vertical step the [sieve argument](LOWER.md) gives infinitely many starts where a chosen position is prime and a second chosen position has at most three prime factors, with multiplicity. This is for directed positions specified before sorting. A separate bound for all six positions of a fivefold row gives one prime and at most 29 factors in total in the remaining five, or 27 using a published numerical bound. Neither version guarantees two primes. Other positions can be required to avoid any fixed finite list of prime divisors.
2. **What does changing the geometry buy us?** For a variable direction and length, fixed throughout each run, [the longer-edge argument](DILATION.md) applies Theorem 12.1 of Wataru Kai's preprint. It gives infinitely many all-prime realizations of each locally admissible fixed route, even requiring prime $h$. In particular it applies to the four-round example above and every fixed number of centered fives. The step can be small relative to the starting radius. The theorem needs two free coordinates for the step. Fixing it at the shortest length breaks the argument.
3. **How many different routes are possible?** A route passes the local test if for each prime divisor some start avoids that divisor at every required position. The start can vary by divisor. The [sevenfold classification](ROUTES.md) shows that sufficiently long runs must repeat the same neighboring-pair choice except possibly at their first two and last two transitions. It also rules out perpetual success from any single shortest starting edge even if we let the choices vary freely.

For the original shortest step, passing every divisibility test is only a necessary condition for large primes. For the longer step with arbitrarily large prime $h$ and arbitrarily large prime positions, it is also sufficient by the cited preprint. Every individual route has distinct fractions as required there. The same reductions at 5 and 7 that force the order and middle choices for the shortest step apply when $h$ is coprime to 35, by dividing by the step multiplier modulo those primes.

## From exponential choices to a linear count

With $L$ rounds at scales five or seven there are $2\cdot8^{L-1}$ histories before testing. The [combined count](TOTAL.md) for $L\ge302$ is

$$
A(L)=5L+\begin{cases}
17 & L\equiv0\pmod3,\\
21 & L\equiv1\pmod3,\\
19 & L\equiv2\pmod3.
\end{cases}
$$

For $119\le L\le301$ add two. At 1,000 rounds exactly **5,021** routes pass individually. A [common starting pair](COEXIST.md) changes the question. For $L\ge69$, at most $L+1$ routes pass together. Only the family that always keeps the middle pair achieves that maximum, one path for each possible number of initial sevens. At 1,000 rounds this is **1,001**. The shared maximum can be realized in primes with a variable edge under Kai's theorem because the centered family has distinct reduced offsets after merging shared points. We do not know if it can be attained on shortest edges. The large-depth statement is mathematical, with no explicit thousand-round prime tuple computed.

[count.cpp](count.cpp) is an independent check through depth 306. It follows rational subdivisions of the starting interval modulo split primes through $2+6\cdot306$, marking every position as it goes. Larger primes have more residues than there are positions. It uses the proven order and middle rules, with no template or period assumption in the enumeration. Its [counts](counts.csv) agree with the 40-window enumeration, and with both long formulas over their overlapping ranges.

## Reproduction

From this directory, use Python 3.10+ with assertions, Node, a C++17 compiler and Lean 4.19.0. The following checks do not require large input tables.

```sh
python -B witness.py
python -B lower.py
python -B routes.py
python -B total.py
python -B coexist.py
node check.js
lean -DwarningAsError=true ../lean/Eighteen.lean
c++ -O3 -std=c++17 count.cpp -o /tmp/pl-count
/tmp/pl-count > /tmp/pl-counts.csv
cmp counts.csv /tmp/pl-counts.csv
python -B ../branches/four/extension/certificate.py
```

[find.cpp](find.cpp) is an exploratory candidate finder. It scans midpoints divisible by 7 with $0\le c,d<63232$, prefilters using split primes and uses three probable-prime bases. Its filters can miss examples. Only positive results checked independently in `witness.py` are reported. The commands below replay the targeted slices with OpenMP. Omit the last number to scan the larger exploratory windows.

```sh
g++ -O3 -march=native -fopenmp -std=c++17 find.cpp -o /tmp/pl-find
/tmp/pl-find prime 97
/tmp/pl-find any 19
/tmp/pl-find any 43
```

Use `python -B witness.py --write` to regenerate the website data. See the [original-edge reproduction instructions](../branches/four/extension/README.md) for the slower exhaustive search. The next milestone is an independently reviewed proof of the route classification and a search for the smallest possible multiplier $h$ for four fives. A smaller example alone cannot exclude other multipliers at unbounded starting size.

# From two individual squares to whole intervals

This extends the per-candidate calculation in **BRACKET.md**. Under the same exact coefficient and unit-gain assumptions, let $R(X)$ be the smallest residual phase budget (in radians, per mode) permitting at least one incorrect classification of an odd integer $3\le m\le X$. Use the rule "prime if the coefficient magnitude is at most $m+1$." A single mode can contribute to many outputs with the same residual phase.

For $X=P^2$ let

$$
L=\sqrt{\frac{2000P}{b(P^2+P+1)}},\qquad U=\arctan(50/t).
$$

The following interval bounds are $L<R(X)\le U$. Decimal angles are rounded for display.

| $X$ | $(P,b,t)$ | Safe through | Failure by | Relative bracket width |
|---:|---:|---:|---:|---:|
| 259081 | (509, 9670, 2479) | 1.153821079° | 1.155466156° | < 0.15% |
| 994009 | (997, 9633, 3463) | 0.826402003° | 0.827198940° | < 0.10% |

**Extension to one million.** The second bracket also holds for all 499,999 odd candidates from 3 through 1,000,000. There are no additional prime squares because 998, 999 and 1000 are composite. For the remaining composites the projection inequality below still holds, since $8L^2=15952000/9584902431<2000/1001^2$ in the second row.

## Why checking only a few squares works

For primes the triangle inequality rules out errors. Every composite $m$ except a prime square has distinct proper divisors $d,m/d$ with $1<d<\sqrt m$. Thus its ideal coefficient satisfies $\sigma(m)\ge m+1+2\sqrt m$. With $|\delta_i|\le L$, each term has real part at least $1-8L^2$ after common phase removal. Consequently a sufficient condition to protect all these composites at once is

$$
8L^2 < \frac{2P}{(P+1)^2}
\le \frac{2\sqrt m}{m+1+2\sqrt m}.
$$

The first inequality is checked rationally in both rows. For a prime square $m=q^2$, the same projection applies if $8L^2<q/(q^2+q+1)$. For any remaining $q<P$, compute the integer variance certificate of **BRACKET.md** and verify directly that its upper bound $V$ satisfies

$$
V\,(q^2+q+1)L^2 < 2q.
$$

This makes the measured magnitude strictly greater than $q^2+1$. The terminal square $P^2$ uses both the lower and upper certificates of **BRACKET.md**. A failing sign pattern at the terminal square is enough to make at least one error anywhere in the interval. The strict lower bound on $R(X)$ follows by continuity and finiteness of the candidate list, since all composite inequalities are strict and primes can never fail.

| $X$ | Smaller odd prime squares cleared by projection | Additional variance certificates | Terminal square |
|---:|---:|---:|---:|
| 259081 | 62 | 33 | 1 |
| 994009 | 108 | 58 | 1 |

Run **phase_range.py** with **phase_bracket.py** in the same directory using Python 3.9+ and NumPy. The range script repeats the two terminal checks. It verifies the sufficient inequalities with exact integer and rational comparisons after searching numerically for the integer factors. It does not estimate random error rates, allow gain errors, or address finite sampling. A wider set of measured error types would require a different budget.

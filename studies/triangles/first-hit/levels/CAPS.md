# A smaller factor allowance across all ten readings

**Analytic draft for review.** This result allows composite readings. Its coefficients have been checked by exact rational arithmetic. The proof uses the prime-step distribution and averaged local products in the [earlier analysis](../survival/FACTORS.md), plus a [joint sieve in the step lattice](lattice.md). It has no Lean proof. The calculation does not use the new experimental data.

## 1. The restricted first radius

Keep the step genuinely prime and all ten norm forms. Use [the previous notation](../survival/FACTORS.md#1-statement-and-meaning) with $N_*=58$, $y=S^{1/58}$, $R=\lfloor t L_y^5\rfloor$ and $\mu=2C_{10}t^2$. We count only distinct squarefree readings different from the step, free of rational prime factors through $y$. The unrestricted screened count is $A$. Write $a_i$ for the number of prime factors of reading $i$ and $Y$ for the count after the listed additional restrictions. The middle column is for any fixed $t>0$. The last uses $\mu=1000$. All lower bounds are rounded down.

| Restriction within one row | Lower limit of $\mathbb E Y/\mu$, at least | Lower limit of coverage, at least |
|---|---:|---:|
| Every $a_i\le9$ | 0.2788 | 0.240 |
| Every $a_i\le10$ | 0.7268 | 0.688 |
| Every $a_i\le10$, at most two equal 10 | 0.5774 | 0.539 |
| Previous line and $\sum a_i\le84$ | 0.5463 | 0.508 |
| Every $a_i\le10$ and $\sum a_i\le78$ | 0.6232 | 0.585 |

Thus even with both restrictions in line four the median has order $(\log h)^5$. The last line is a tradeoff. At small enough fixed $t$ the upper mean bound on $A$ gives coverage below half. The restrictions are nested in radius for each fixed shell. There is no effective starting shell or conclusion that one of the readings must be prime. Requiring every $a_i\le9$ still falls short of a median bound by this method. The exponent of $y$ differs from the earlier calculation, so comparisons of the numerical percentages refer to different tests.

## 2. Two upper bounds for a list of divisors

Use the [centered squares and CDF estimates](../survival/FACTORS.md#2-arithmetic-inputs-and-two-moments-before-the-factor-cap). Set $g=8$, $u_{\min}=5$, $H=N_*-1/g=57.875$. The support in powers of $S$ for direct prime-step transfer is $H/N_*<1$. Here use the estimate for **any** fixed $c_0<1$ in [BOUNDED_FACTORS §2](../prior/BOUNDED_FACTORS.md#2-what-the-distribution-theorem-supplies), for instance $c_0=0.999$. For the smooth first-moment square take $u=(H-1)/2$, and for the hard pair upper square use $v=H/2$. Set $p=1-F_{10}(u-2)$, with $F$ replaced by its certified lower grid values. As in the earlier proof the limiting relative mean deficit and excess for $A$ are bounded above by $e_-=5p/(1-p)^2$ and $e_+=(1-p)^{-2}-1$. Its second factorial moment divided by $\mu^2$ has upper limit at most $B_2=1/F_{20}(v)$.

Take either a designated reading ($k=1$) or all readings ($k=10$) and consider the event of at least $n$ factors in total on these $k$ positions. Mark any $n$ of them. Each supplies a distinct split prime ideal of norm $q>y$ at the selected position. Within a reading this follows from squarefreeness. Between two readings a common ideal would divide $(r_1m_2-r_2m_1)Z$, a nonzero element with norm $O_t((\log S)^{10})<y$ eventually. Conjugate ideals above one rational prime are allowed.

For an ordered prefix of $d$ distinct such divisors put $i=\lfloor g\log_y q\rfloor$ for each divisor, and define
$$
 M=(2N_*-2u_{\min})g-1=847,\quad
 D=2kN_*g-M,\quad j=M-\sum_{\rm prefix} i,\quad r=n-d .
$$
Each reading is $O(S^2)$, so by integrality the remaining marked indices sum to at most $D+j$ for large $S$. Maintain $j\ge d$. At a stop put $w=u_{\min}+(j-d)/(2g)$. The prefix product has norm at most $y^{(M-j+d)/g}$.

* The [lattice bound](lattice.md) permits support $2w+(M-j+d)/g=2N_*-1/g$. Its cost, apart from the product of reciprocal unit-group sizes, is $2N_*/\int_0^w F_{10}(x)\,dx$. A lower bound on this integral is the left Riemann sum of the lower grid values, held constant after 50.
* When $w'=w-N_*/2\ge1$ and the computed lower CDF is positive, direct prime-step transfer permits a hard square at $w'$ with support $H$. Its cost is $1/F_{10}(w')$.

Use the smaller available upward-rounded cost. This choice is fixed by the integer state. Within either collection of terminal lists the modulus coefficient bound remains exponential in the number of prime ideal divisors, since there are only boundedly many ways of ordering a list of length at most $n$ and assigning its positions. The estimates transfer the sums, even though a pointwise relative estimate for each prime congruence is unavailable.

## 3. Continuing a list and combining losses

As in [the earlier deletion recursion](../survival/FACTORS.md#4-deleting-starts-with-too-many-factors), at any state one may instead choose $g<v_0\le j-d$ integral with $r v_0>D+j$. Branch on every unused divisor of index $i<v_0$ with weight $(v_0-i)/(rv_0-D-j)$. These weights sum to at least one over the remaining marked factors. The child state is $(r-1,j-i)$. By positivity we may drop the distinctness restriction when summing the *numerical* upper bounds. Each bin has limiting reciprocal cost at most $k\log((i+1)/i)$, by the split-prime sum and the $k$ possible positions. Thus the same minimum-cost recursion applies with these new bin and stopping costs. The code uses the previous upward rational logarithm bound and downward CDF grid.

Let $D_{n,k}$ be its initial cost per specified set of positions. Write $a=10D_{10,1}$ and $b=10D_{11,1}$. These bound the limiting expected numbers, normalized by $\mu$, of occurrences of a reading with at least ten or eleven factors respectively. Symmetrization is used on the total counts, which are invariant under negation and reflection of the step. Write $M_j$ for the number of positions with at least $j$ factors **in a row**. Failure of the mixed restriction in line three has indicator bounded by
$$
 (M_{10}+2M_{11})/3.
$$
Indeed a position with eleven factors contributes at least three to the numerator, and otherwise failure requires three positions with ten. Add $D_{85,10}$ for the total cap in line four, or use $b+D_{79,10}$ for line five. No independence assumption enters this union bound.

For any resulting cost $D_*$ use $\ell=1-e_--D_*$ as the normalized mean floor. As in [the coverage calculation](../survival/FACTORS.md#5-coverage-without-a-pair-estimate-for-the-deleted-rows), $Y\le\mu\mathbf1_{Y>0}+(A-\mu)_+$ gives
$$
 \liminf\Pr(Y>0)\ge \ell-\tfrac12\left(e_++\sqrt{B_2-1+2e_-+(1+e_+)/\mu}\right).
$$

[Code](caps.py) · [Record including additional thresholds](caps.txt). Intermediate floating-point displays are illustrative only. The lower floors use rational inequalities including squaring after checking the sign.

# Exact cutoffs for partial moments of the ten readings

**A theorem about the comparison model.** Suppose the total number of survivors and the first few moments of the number of semiprime readings agree with the independent benchmark. How restrictive must the initial test be to force a positive mean of genuine hits? At exponent $0.47$ one moment can fail while two suffice. We give all the thresholds and distinguish them from any claim about actual prime frequencies.

This is an application of the classical [Boole–Bonferroni linear program of Prékopa](https://doi.org/10.1287/opre.36.1.145). For the benchmark its normalized version is exactly the [minimum all-ones probability studied by Benjamini, Gurel-Gurevich and Peled, §4.9](https://www.math.tau.ac.il/~peledron/homepage_files/K-wise_extended_abstract_2.pdf#page=11), with success probability $1/(1+q)$. Indeed assign a one to each prime position and, conditional on the number of zeros, choose their positions uniformly. The first $k$ count moments match the binomial law exactly when any $k$ bits have the independent law, by expansion of falling factorials and inclusion-exclusion. Conversely averaging over permutations leaves the all-ones probability unchanged. The threshold computation below specializes these methods to the ten readings.

## 1. What the moments guarantee

Use the [prime and semiprime setup](parity.md) with $1/3\le\beta<1/2$. Keep starts where all ten readings $n$ have no prime divisor through $n^\beta$, with the usual size and distinctness checks. Write $H_d$ for the expected number of survivors with exactly $d$ semiprime readings, $0\le d\le10$. Every reading of such a start is either prime or semiprime. Define

$$
 q=\log((1-\beta)/\beta),\quad b_d(q)=\binom{10}{d}q^d,\quad T=2C_{10}t^2.
$$

In the comparison model $H_d=T b_d(q)$. Only the first $k$ moments and the total mass will be used, equivalently the signed correlations through order $k$ in the linked note. The common divisibility test still uses all ten positions.

For any nonnegative masses $h_d$, let $L_k(h)$ be the smallest mass at zero among nonnegative alternatives with the same moments of orders $0$ through $k$. For $1\le k<10$ let $\mathcal A_k$ be the sets of $k$ distinct roots in $\{1,\ldots,10\}$ whose polynomial $P_A(d)=\prod_{r\in A}(1-d/r)$ is nonpositive at all integers $1\le d\le10$. Then

$$
 \boxed{L_k(h)=\max\left(0,\max_{A\in\mathcal A_k}\ \sum_{d=0}^{10}h_dP_A(d)\right).}
$$

**Proof.** Each allowed polynomial gives a lower bound because it lies below the indicator of zero. For equality, minimize $w_0$ over $w_d\ge0$ with $\sum_d d^j w_d=\sum_d d^j h_d$ for $0\le j\le k$, taking $d^0=1$. This finite linear program has a feasible point and is bounded. By linear programming duality its value is the maximum of $\sum h_dP(d)$ for polynomials of degree at most $k$ with $P(0)\le1$ and $P(d)\le0$ at the ten positive nodes. The feasible polyhedron contains no line because values at the eleven nodes determine the polynomial. Hence a maximum occurs at a vertex. At least $k+1$ distinct inequalities bind there. If zero is absent from the binding nodes the polynomial vanishes identically. Otherwise a nonzero vertex has value one at zero and exactly $k$ positive roots, giving precisely the candidates above.

The signs give a quick enumeration. Every candidate has root 1. Pair the second root with the third, the fourth with the fifth and so on. Each pair must be consecutive to exclude positive values between them. For even $k$ the last unpaired root must be 10. These rules also suffice. More generally for $N$ readings an even-order benchmark bound is the preceding odd-order bound for $N-1$ readings because the factor $1-d/N$ changes $\binom Nd$ to $\binom{N-1}d$.

## 2. Thresholds

For $h_d=b_d(q)$ each candidate expectation has constant term one, other coefficients nonpositive, and at least one strictly negative coefficient. It decreases strictly for $q>0$ and has a unique positive root. Let $q_k$ be the **largest** such root at degree $k$, and set $\beta_k=1/(1+\exp(q_k))$. Then

$$
 L_k(b(q))>0\quad \Longleftrightarrow\quad \beta>\beta_k.
$$

At equality the sharp lower bound is zero. The polynomial attaining the threshold need not be optimal at other exponents.

| Order $k$ | Candidates | Roots attaining the threshold | $q_k$ | $\beta_k$ |
|---:|---:|---|---:|---:|
| 1 | 1 | 1 | $1/9$ | 0.472250765 |
| 2 | 1 | 1,10 | $1/8$ | 0.468790627 |
| 3 | 8 | 1,3,4 | 0.264425467 | 0.434276143 |
| 4 | 7 | 1,3,4,10 | 0.304144601 | 0.424544615 |
| 5 | 21 | 1,3,4,6,7 | 0.459882359 | 0.387013732 |
| 6 | 15 | 1,3,4,5,6,10 | 0.529935834 | 0.370531854 |
| 7 | 20 | 1,3,4,5,6,7,8 | 0.707075390 | 0.330245394 |

The last threshold is formal, below the permitted $1/3$. Thus order seven suffices throughout this range in the benchmark. The [exact checker](../checks/check_frontier.py) verifies the winner against every other candidate by evaluating rational polynomials on both sides of the winning root. Rational Taylor bounds for the exponential certify the [decimal enclosures](../checks/check_frontier.txt).

## 3. Why testing two positions helps near 0.47

The first two polynomials are $1-d$ and $(1-d)(1-d/10)$. The latter adds $d(d-1)/10$ to the former. It uses the expected number of pairs of semiprime positions, removing part of the multiple charge against starts with several semiprimes. The two benchmark expectations divided by $T$ are

$$
 (1+q)^9(1-9q),\qquad (1+q)^8(1-8q).
$$

At $\beta=0.47$ the first is negative and the second is positive. The corrected statistic is directly checkable in the [archived sample](../isolation/README.md#how-much-of-the-primality-test-is-necessary). Reapplying $n^{0.47}$ to the 997-filtered trace gives 7,472 survivors and a linear total of $-607$. The quadratic total is $952/5$, a certificate for at least 191 genuine starts in that finite sample. This comparison is retrospective. The independent prime tests actually found 2,391. The fixed 997 filter is an extra finite restriction. [Recount](../checks/marked_trace.py) · [Output](../checks/marked_trace.txt).

For actual prime scales any of these polynomials would give a positive coverage criterion if the corresponding weighted sum had strictly positive limit inferior, by [the second moment bound](../prior/RADIUS.md#2-a-bound-for-multiple-successes). Matching all the benchmark moments through the indicated order up to errors tending to zero is sufficient above its threshold. The reverse implication about zero mass below threshold concerns only nonnegative alternatives constrained by those moments. The arithmetic of the ten readings may impose further restrictions. No required positive lower estimate at growing scales has been proved here.

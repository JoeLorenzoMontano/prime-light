# How much can a small set of erroneous reading values change?

**Research draft.** At the original radius, even a set of reading values chosen after seeing every start cannot change the limiting coverage if it has size $o(S^2/\log S)$ and all accepted values pass a fixed positive power cutoff. This also gives a packing criterion for genuine hits. The argument does not establish their existence in positive proportion.

## 1. Incidence estimate

Use the [ten-prime setup](../README.md#definition-and-conjecture) with $L=2\log S$, $R=\lfloor TL^5\rfloor$ and $T>0$ fixed. Let $\mathcal H$ be the eligible prime step norms in the shell, $N_0=|\mathcal H|\asymp S^2/L$. Always use the positive representation $H$ for each. For $0<\beta_0\le1/2$ fixed, retain starts with ten distinct readings above seven and different from the step norm, each free of prime factors at most $n_i^{\beta_0}$. Write $D(n)$ for the total number of occurrences of the rational integer $n$ as a reading among these retained starts over the entire shell.

For each fixed positive integer $j$,

$$
 \sum_n D(n)^j \ll_{j,T,\beta_0} N_0 .                \tag{1}
$$

**Proof.** A retained number $n$ has at most $\lceil 1/\beta_0\rceil$ prime factors counted with multiplicity, so the number of elements $P$ of norm $n$ in $\mathbb Z[\delta]$ is bounded in terms of $\beta_0$, where $\delta=\sqrt{-3}$. Indeed in the Eisenstein integers unique ideal factorization gives at most $\prod_{p^e\parallel n}(e+1)$ ideals of norm $n$, each with six generators. Fix a reading position $i$ and write $D_i(P)$ for the number of retained pairs $(H,Z)$ for which $P=m_iZ+r_i\delta H$. The power-mean inequality gives

$$
 \sum_n D(n)^j \ll_{j,\beta_0}\sum_{i,P}D_i(P)^j .
$$

With $P,i,Z$ given the step is uniquely determined. Expand the power by the number $s\le j$ of distinct starts. We can bound the resulting count by sieving in the coordinates of $P$ instead of the coordinates of $H$. Indeed

$$
 r_i\delta H=P-m_iZ,\qquad
 r_i(m_k Z+r_k\delta H)=r_k(P-(m_i-r_i m_k/r_k) Z).
$$

The anchor $P$ itself gives center zero. In addition each start supplies ten centers in the $P$-plane with coefficients

$$
 \mathcal A_i=\{m_i\}\ \cup\
 \{m_i-r_i m_k/r_k:k\ne i\}.
$$

They are nonzero and pairwise distinct since the ten original slopes are nonzero and distinct. The first center enforces the small prime tests on the reconstructed step. It is permissible for an upper bound to forget the integrality, sign and shell restrictions on that step after imposing its small tests.

Connect two starts when the corresponding center sets intersect. With $b$ connected components there are $O_j(R^{2b})$ possible tuples, since every start in a component is a positive rational multiple of a chosen root by one of a bounded number of ratios. The $M$ distinct nonzero centers satisfy $M\ge10b$. Clear the fixed denominators of all centers and let $\Delta$ be the product of norms of their pairwise differences including differences with zero, using distinct centers. The [exceptional weight bound](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) gives $\sum W(\Delta)\ll_j R^{2b}$ for each fixed configuration. Its proof only needs that each cleared difference depends linearly with a nonzero coefficient on at least one free root variable. Exclude the finite list of primes dividing fixed coefficients and denominators as there.

Since $S^2<n_i<(12S)^2$, the coordinates of $P$ are $O(S)$. At regular split primes $\ell\le S^{\min(\beta_0,1/10)}$ outside $\Delta$ the displayed identities force avoidance of exactly $M+1$ distinct center residues per field coordinate. The [sieve square](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) with this reduced power cutoff gives

$$
 \#\{P\text{ for the tuple}\}
 \ll_{j,\beta_0} S^2 W(\Delta)/L^{M+1}.
$$

The sum per configuration is $O_{j,T,\beta_0}(S^2/L)$ by $R^{2b}\le T^{2b}L^{10b}$. This proves (1).

## 2. Robustness to replacing the prime test

Let two tests accept only reading values passing the power cutoff above, and suppose they differ on a set $E$ of integers in the reading range. Keep the genuine step distribution. For each $h$ compare the two sets of accepted starts in the full box. Their expected symmetric difference in cardinality is at most

$$
 N_0^{-1}\sum_{n\in E} D(n)
 \ll_{j,T,\beta_0} (|E|/N_0)^{1-1/j}
 \qquad (j\ge2).
$$

The same estimate bounds the probability of any disagreement at any subradius. Thus even adversarial deletions of $o(N_0)$ prime labels, or additions of $o(N_0)$ composite labels passing the cutoff, do not affect the limiting law. More generally two bounded nonnegative weights supported on such labels whose absolute differences sum to $o(N_0)$ have the same mean product statistic up to $o(1)$, by telescoping the ten factors and using (1) with $j=2$. This uses global approximation on individual labels, a different hypothesis from the low-order comparisons in [the nine-reading obstruction](nine.md).

## 3. A packing reformulation

Now take $\beta_0=1/2$, so all the labels are genuine primes. Use each prime, whether a step or a reading, as one vertex and each hit $(h,Z)$ as one edge on eleven vertices. Distinguish different hits even if they give the same set of labels. The degree of a vertex $n$ is $d(n)=D(n)+\mathbf1_{n\in\mathcal H}X(n)$, with the step count $X(n)$ interpreted as zero outside the shell. Equation (1) and the [original step second moment](../prior/RADIUS.md#2-a-bound-for-multiple-successes) give $\sum_n d(n)^2\ll_T N_0$.

If a positive lower limiting fraction of steps is covered, the number of edges is $\gg N_0$. Any set $A$ meeting every edge then satisfies

$$
 N_0\ll\sum_{n\in A}d(n)
 \le |A|^{1/2}\Big(\sum_n d(n)^2\Big)^{1/2},
$$

so $|A|\gg N_0$. The vertices of any maximal family of pairwise disjoint edges meet every edge. Consequently a positive lower limiting fraction of covered steps is **equivalent** to the existence for all sufficiently large shells of $\gg N_0$ hits whose prime labels, including the steps, are all mutually disjoint. The converse holds because these hits necessarily cover different steps. This rules out a scenario where positive coverage depends on a vanishing fraction of shared prime values.

## Checks

The [coordinate checker](../checks/check_recenter.py) tests the identities and split reductions on small inputs. [Recorded output](../checks/check_recenter.txt). The [finite isolation study](../isolation/README.md) also checks the distinct prime labels in a selection with one hit per covered scale. These checks cannot establish any lower bound on the number of disjoint hits as $S$ increases.

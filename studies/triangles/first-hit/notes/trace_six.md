# Correlations with a higher power at one position

**Analytic draft.** We bound how much higher powers can contribute to *joint* counts, gaining a factor for every other required position. A second bit from the signed count suppresses all powers below the seventh. These bounds still leave the main contribution from true primes open.

## 1. The signed residue

Use the [primitive parity and signed count](../coordination/proof.md). Put

$$
 F_2(n)=B(n),\qquad F_7(n)=B(n)\,\mathbf 1_{T(n)\equiv 2\bmod6}
$$

and set both to zero outside $n>1$, $n\equiv1\bmod6$. For $p\equiv1\bmod6$ prime,

$$
 T(p^e)\equiv e+1\pmod6 .
$$

Indeed the canonical list contains $e+1$ points. Each pair of conjugates contributes $2A\equiv2\bmod6$ because $A\equiv1\bmod3$, regardless of its parity. For even $e$ the one axial point contributes $p^{e/2}\equiv1\bmod6$. Equivalently $T_0=1,T_1\equiv2$ and the recurrence reduces to $T_{j+2}\equiv 2T_{j+1}-T_j\bmod6$. [Lean checks the recurrence implication](../../lean/TraceModSix.lean) given those input residues.

Thus $F_7$ selects precisely $p^e$ with $e\equiv1\bmod6$ among powers of the split primes and accepts no other numbers. The first possible extra exponent really is seven, since $T(7^7)=752$. For $D=2,7$, the filter $F_D$ never rejects an eligible prime and every extra label has exponent at least $D$.

## 2. Joint error bound

Use the [original prime steps](../README.md#definition-and-conjecture) with $S^2<h\le4S^2$, fixed depth $q$, $k=4q+2$, and $1\le R\le S$. Fix **any** nonempty subset of $j$ of the $k$ positions. Sum over starts of radius at most $R$ the product of $F_D$ at the selected positions. Denote this count by $Y_D$, and the count with prime indicators by $Y$. In both require the selected readings to exceed seven. Any common geometric restrictions, including the original distinctness exclusions, are allowed. Then

$$
 0\le \mathbb E_h(Y_D-Y)
 \ll_q \frac{R^2}{S^{2-2/D}\log^j(2R)}. \tag{1}
$$

One application with $j=k$ bounds the probability of **any** extra complete row through $R$, hence any discrepancy of first-hit events at all smaller radii. This goes to zero whenever
$R=o(S^{1-1/D}(\log S)^{k/2})$. Taking $j=1$ and summing over sites instead bounds discrepancies of individual labels, with just one logarithm in (1). At the conjectured radius $R\asymp (\log S)^{k/2}$ the full-row error has an additional factor $O_q((\log\log S)^{-k})$ compared with merely counting possible higher powers. No assumption of independence enters.

### Proof

Write $\delta=\sqrt{-3}$, $Z=a+b\delta$, $H=c+d\delta$ and $E_i=m_i Z+r_i\delta H$. Every reading has norm $O_q(S^2)$. Among points in this range whose norm is a split prime power of exponent at least $D$, there are $O_q(S^{2/D}/\log S)$ possibilities, including all signs. Indeed for exponent $D$ use the prime upper bound and at most $2(D+1)$ representations per norm. All larger exponents together cost $O_q(S^{2/(D+1)}\log^2 S)$.

First discard starts where one selected position has base prime at most $U=\lfloor R^{1/10}\rfloor$, allowing exponents starting at one. There are $O_q(U\log^2 S)$ possible points there. A point and a start determine the step. After division by the $\asymp S^2/\log S$ prime scales, their total contribution is

$$
 O_q(R^2 U \log^3 S / S^2).
$$

This is absorbed by (1) since $U\le S^{1/10}$ and $1/10<2/D$. This handles small norms as well as high powers of small primes.

Now fix an extra selected position $i$ and fix its entire point $E_i=E$ of prime power norm with base exceeding $U$. Count the possible starts $Z$, ignoring integrality constraints on $H$ when taking upper bounds. The step and other selected positions obey

$$
 r_i\delta H=E-m_i Z,\qquad
 r_i E_l=r_l E+(m_l r_i-r_l m_i)Z\quad(l\ne i).
$$

We may sieve these $j$ forms at all split primes up to $U$ outside a finite set depending only on $q$. Omit small primes through $10(k+1)$ and the divisors of the nonzero coefficients, denominators and cross differences. In each field coordinate the roots in the variable $Z$ are distinct multiples of the unit $E$. Indeed their multipliers are $1/m_i$ and $-r_l/(m_l r_i-r_l m_i)$, all different because the slopes $m_l/r_l$ are distinct and nonzero. All selected norms and the prime step must avoid these primes. For each remaining split prime $p$ the excluded fraction is $1-(1-j/p)^2$.

Apply the [elementary upper sieve](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) to the two integer coordinates of $Z$, with side parameter $R$, support $U$ and $j$ roots in each component. The centered square costs $O_q(R^2 G+R U^4)$ with $G\gg_q\log^j(2R)$ by the split-prime product. On survivors it equals $G^2$. This gives $O_q(R^2/\log^j(2R))$ possible starts uniformly in $E$, also valid for bounded $R$ by enlargement of the constant. Multiply by the first point count, sum over the marked positions and divide by the prime scale count. This proves (1).

## 3. A bound at every step

For $F_7$ alone, at every eligible $h$ and $R\le S^{6/7}$, the number of individual extra labels throughout the box is $O_q(\log S)$. In particular this bounds the number of extra rows pointwise. It does not exclude a single earlier false hit.

Fix the position, so $E$ is within $O_q(R)$ of $r\delta H$ and $|E|\asymp_q S$. All possible norms lie in an interval of length $O_q(SR)$. For each $e\ge19$ at most one integer $e$-th power occurs for large $S$, since successive powers there have gap $\gg_q S^{2-2/e}\ge S^{36/19}$ while $SR\le S^{13/7}$. Each such norm $p^e$ contributes only $O_q(1)$ points in this box. In fact its points have the form $\pm\pi^i\bar\pi^{e-i}$ with $0\le i\le e$, $N\pi=p$. Two distinct such points have distance at least $p^{(e-|i-i'|)/2}$ by taking the common factor out of the difference. If $|i-i'|\le e/14$ this is $\gg_q S^{13/14}$, exceeding the box diameter for large $S$. Thus only a bounded number of indices occur. There are $O_q(\log S)$ possible exponents.

For the two remaining exponents $7,13$, fix the sign and index $i$. The radial coordinate of $\pi$ is $|E|^{1/e}$ and its angle satisfies $(2i-e)\arg\pi=\arg(\pm E)\bmod 2\pi$. The multiplier is nonzero since $e$ is odd. Consequently $\pi$ is confined to a bounded number of disks of radii $O_q(S^{1/e}R/S)=O_q(1)$, by the mean value theorem and angular width $O_q(R/S)$. Each disk contains only a bounded number of lattice points. Each point $E$ fixes the start, finishing the proof.

## 4. A finite exception

The [independent coefficient replay](../checks/check_trace_six.py) evaluates the triangular coefficients at all 1,807 higher powers of split primes through one billion and checks the congruence. Only $7^7,13^7,19^7$ pass. Over all 10,996 archived prime scales through 250,000, with **radius capped at 512**, every reading is below one billion. Invert the position formula at all 48 oriented points above those three powers and check every resulting candidate with direct primality or one of the three extra values.

There was [one extra ten-position row](../checks/check_trace_six.txt), at $h=63391$, $(a,b)=(29,119)$, with $7^7$ as the extra value. Requiring all readings to avoid divisibility by seven removed it. That last check was retrospective and does not exclude other powers in general.

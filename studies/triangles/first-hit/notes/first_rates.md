# Predicting the early survival rates on individual prime scales

**Analytic draft for review.** Start without any prime labels on the ten readings. Impose every earlier test, in increasing order. On most prime scales the fraction of the current rows that pass at one position from exponent $b$ to $d$ is close to $b/d$. There is a simultaneous estimate even for rare failures. A separate argument predicts the cumulative rate in each column for arbitrarily fine meshes. The upper exponent must tend to zero for the errors proved here to vanish.

## 1. What can be predicted

Use the [original ten readings](../README.md#definition-and-conjecture), the positive representative of a uniform eligible prime scale $h$ in $(S^2,4S^2]$, $L=\log S^2$, and radius $\lfloor tL^5\rfloor$ with $t>0$ fixed. Let $C_b$ count rows satisfying the original exclusions and having no prime divisor through $v^b$ in any reading $v$. For a position $j$ let $q_j(b,d)$ be the fraction of these rows whose reading at $j$ also passes through $v^d$. The denominator always uses all ten positions through $b$. Use one for empty lists.

Fix $0<\alpha<1$ and $0<\epsilon\le1$. Let $L^{\alpha-1}\le B=o(1)$. With probability tending to one over $h$, the following hold simultaneously.

* For all $L^{\alpha-1}\le b\le B$, $C_b\asymp b^{-10}$.
* For the same $b$ and $b\le d\le2b$, prescribe failures in positions $F$ and passes in disjoint positions $G$ in the next interval. Leave other positions unrestricted. Let $P$ be the fraction of current rows meeting this prescription and set $\pi=(1-b/d)^{|F|}(b/d)^{|G|}$. Then
$$
 \boxed{|P-\pi|\ll b^{\epsilon/4}\max(\pi,b^{10-\epsilon}).} \tag{1}
$$
* For **every** finite mesh $L^{\alpha-1}\le b_0<\cdots<b_m\le B$ with $b_{i+1}\le 2b_i$ and for each position separately,
$$
 \boxed{\prod_{i<m}q_j(b_i,b_{i+1})
  =\frac{b_0}{b_m}\big(1+O(b_m^{\epsilon/4})\big).} \tag{2}
$$

Thus a single failure fraction has small relative error for $1-b/d\ge b^{10-\epsilon}$, where even the last such cells have expected counts on the scale of $b^{-\epsilon}$ or more. Formula (2) needs **no minimum width**. One may choose the mesh after seeing the data. Multiplying over the ten positions gives $(b_0/b_m)^{10}$ with the same order of relative error. All constants may depend on $t,\alpha,\epsilon$. Taking $\epsilon=1$ is sufficient in (2).

## 2. Transfer for a fixed collection of readings

Work first over all four representatives $\pm H,\pm\bar H$ for each prime step. Any exceptional probability then increases by at most four upon restriction to the positive representative. Fix a dyadic block $\beta\le b\le2\beta$, with $\beta\ge L^{\alpha-1}$ and $\beta\le B$. Allow individual cutoff exponents between $\beta/2$ and $5\beta$. Set $M=\beta^{-10}$.

We detail the accuracy needed on short intervals. For any fixed number of specified rows, possibly repeated, tests of survival with these exponents can be averaged by the [prime-step block comparison](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples). In the residue model the step is independently uniform among units at each field. The comparison costs relative
$$
 \eta(\beta)=O\big(\exp(-c\beta^{-1}\log(1/\beta))\big)
$$
and absolute $O_A(L^{-A})$ for every fixed $A$. A missing test is allowed. For deterministic cutoffs use the largest endpoint $y\le\exp(6\beta L)$ for the block partition and impose just the active tests in each field. The block mean stays bounded for each fixed tuple size. Take truncation parameter $\lfloor1/(200\beta)\rfloor$. The support $C_0y^{4\lfloor1/(200\beta)\rfloor+4}$ is eventually below $S^{1/2}$, and the factorial tail gives the stated relative error. Missing inert tests and geometric exclusions have smaller than arbitrary inverse-logarithmic cost after summing over any fixed number of rows, by the [same estimates as for mixed moments](clock.md#3-mixed-moments-on-actual-prime-scales). Apply geometric slicing only to differences of genuinely different polynomials within a row. Repetition of a row in an expanded moment is allowed.

**Reading-dependent cutoffs.** For any desired precision first partition the prime-norm shell into $O(L^D)$ multiplicative intervals of relative width $O(L^{-D})$ with $D$ sufficiently large. On one such slice with lower endpoint $h_0$, a reading at position $(m,r)$ equals $3r^2 h_0(1+O(L^{-D}))$ uniformly, by expanding the norm and using $R=O(L^5)$. Bracket its cutoff by powers of the two deterministic bounds. The distribution estimate [used in the block comparison](../prior/BOUNDED_FACTORS.md#2-what-the-distribution-theorem-supplies) applies on each slice **in units of the whole shell**. Indeed [Pollack's Lemma 2.3](https://www.pollack-math.net/titchmarsh-final.pdf#page=4) takes the maximum over partial endpoints. Subtract twice and use the actual slice probability as the main mass by the modulus 2 estimate. The packing bound for the weighted estimate still uses the whole shell. Increase the requested logarithmic saving before summing slices. The relative errors multiply the slice masses, which sum to one. Between the two brackets even the sum of reciprocal integers is $O(L^{1-D})$ per endpoint, so their probabilities in the residue model differ by at most this much times a fixed constant. Choose $D$ after fixing the absolute error goal. All tuple sizes below are fixed before taking limits.

Above $x=\exp(\beta L/3)$, distinct centers are distinct nonzero roots in every field, since all cleared nonzero difference norms are $L^{O(1)}$. At each field of size $Q$ replace the divisibility bits of distinct centers by independent Bernoulli variables of parameter $1/Q$, keeping repeated centers identical. The total variation cost is $O(1/Q^2)$ by comparing the probabilities of zero hits, each single hit and multiple hits. The sum over fields is $O(1/x)$. Below $x$ leave the residue law unchanged.

For a single position in this replacement model, conditional on passage through its earlier cutoff, the probability of passage to its later cutoff is $b/d+O_A(L^{-A})$. Indeed its two cutoffs on a slice may use the same base $3r^2h_0$. The ratio of unit products equals the ratio of the logarithms to that precision by partial summation of the prime number theorem in the two fixed progressions modulo six, with classical error, as in [the local product calculation](divisors.md#2-the-inner-count-is-concentrated). Here both logarithms exceed a constant times $L^\alpha$. The use of a common base for the two cutoffs is important for the precision. Thus conditional on a row's earlier survival its reference pattern probability is $\pi+O_A(L^{-A})$.

## 3. High moments of a centered count

For a fixed prescription and endpoints let $Z$ be the number satisfying it minus $\pi C_b$. For every fixed positive integer $k$,
$$
 \mathbb E_h |Z|^{2k}
 \ll_k \sum_{a=1}^k (M\pi)^a + O_{k,J}(M^{-J}) \tag{3}
$$
for any fixed $J>0$. We may work with all representatives for this nonnegative moment.

Expand over $2k$ ordered starts with repetitions. In each row the factor is its prior survival indicator times the difference of the pattern indicator and $\pi$. Expand the failures by differences of survivals to apply §2. The relative error in this signed calculation costs at most a constant times $\eta(\beta)$ times the residue mass of prior survival of all rows. The absolute errors absorb the polynomial-in-$L$ number of tuples.

Join starts sharing a reading center, including repeated starts. For $a$ connected components there are only boundedly many choices of nonroots after fixing one root per component, by [the shared-center argument](../prior/RADIUS.md#shared-centers). The total prior residue mass of such tuples is $O_k(M^a)$. Indeed retain just the root rows, with their distinct centers, through the common lower cutoff $x$ of §2. Use the [singular-series average](clock.md#2-averaging-with-a-power-saving) and $n_R V(x)\asymp M$, where $n_R=R(2R+1)$. Consequently all transfer errors are absorbed in the last term of (3), even for $a=2k$.

An isolated vertex has independent future bits in the replacement model. Conditional on its prior survival and all the other rows' tests, its centered mean is $O_A(L^{-A})$. All tuples with an isolated vertex therefore contribute negligible total error. For the others $a\le k$. Bound all nonroot factors by one in absolute value. Given prior survival of the roots, their future bits are independent and the mean absolute centered factor per root is at most $2\pi+O_A(L^{-A})$. This proves (3).

## 4. Uniformity in the exponent choices

With probability tending to one the common-cutoff counts at $\exp(\beta L/3)$ and $\exp(6\beta L)$ are both comparable to $M$ simultaneously on all dyadic blocks. Indeed for either cutoff $w$, write $\mu=n_R V(w)\asymp M$. The first and second moment argument in [the screened count calculation](clock.md#2-averaging-with-a-power-saving), retaining the error terms rather than requiring $M=L^{o(1)}$, gives
$$
 \mathbb E_h(A(w)/\mu-1)^2\ll M^{-1}+L^{-5/3}+\eta(\beta).
$$
Here $A(w)$ is the common-cutoff count. The first term allows repeated and shared-center pairs by the root bound, and the second is the separated-tuple error with box scale $L^5$. The sum of these bounds over the blocks tends to zero by geometric summation. These common counts bracket all prior lists in the block.

Use a grid in $[\beta/2,5\beta]$ of spacing at most $\beta^{15}$ with $O(\beta^{-14})$ points. Allow independent later grid endpoints for the required failures and the required passes, both at least as large as the earlier endpoint. Equation (3) applies verbatim with this change, using the corresponding product probability $\pi$. Put $p_*=\max(\pi,\beta^{10-\epsilon})$. For fixed endpoints, (3) and Markov's inequality bound the probability of
$$
 |Z|> M\beta^{\epsilon/4}p_*
$$
by $O_k(\beta^{k\epsilon/2})$ since $Mp_*\ge\beta^{-\epsilon}$. Choose $k\epsilon/2>45$. Sum over endpoint triples, the fixed finite family of patterns, and all dyadic blocks. The total tends to zero. More quantitatively, for all sufficiently small $B$ this grid union costs $O(B^3)$. The preceding common-count exceptions cost $O(B^{10}+L^{-5/3}\log L)$, with the factorial tail absorbed. Thus at a fixed sufficiently small boundary $B$ the same bounds hold outside a fraction $O(B^3)+o_S(1)$, with errors in (1) and (2) still depending on the exponents.

To interpolate, the pattern count decreases in $b$ and increases in $d$ for required failures but decreases in $d$ for required passes. Use separate later grid endpoints for the two groups, rounded in the opposite directions to obtain upper and lower bounds. The earlier endpoint is rounded down for an upper count and up for a lower count. If a lower failure interval disappears, use zero as lower count, since the original failure probability is then $O(\beta^{14})$. The change in model probability is $O(\beta^{14})$.

The difference of the two bracketing prior counts is bounded by the sum of ten single-position failure counts on one grid cell. Their model probabilities are $O(\beta^{14})$, so the grid bound makes the difference $O(M\beta^{\epsilon/4}\beta^{10-\epsilon})$. Using the lower bound on list size proves (1).

## 5. Arbitrarily fine cumulative products

Fix one position $j$. On a step starting at $b$ with $p=1-b/d\ge b^3$, (1) for a single failure gives
$$
 \left|\log q_j(b,d)-\log(b/d)\right|\ll b^{\epsilon/4}p
$$
since $b/d\ge1/2$. Summing these costs gives $O(b_m^{\epsilon/4})$ by comparison with $\int_0^{b_m}u^{\epsilon/4}\,du/u$.

To include arbitrarily small steps, start each group at $a$ and end at the first mesh point $c$ with $1-a/c\ge a^3$, or at the final point if no such point remains. For every group reaching that threshold, including a possible final such group, separate its last step and treat the preceding piece as a short group. If the threshold is never reached the entire last piece is short. If the last step has $1-b/d\ge b^3$ apply the preceding bound. Otherwise put it back in the short group. Thus each original group has at most one short piece $[a,z]$, with $1-a/z\ll a^3$, and at most one separately estimated step. There are $O(\beta^{-3})$ groups starting in each dyadic block, since all but possibly the last advance the logarithm by at least $\beta^3$.

On the short piece let $F$ count the rows alive at $a$ that would fail position $j$ by $z$. By (1),
$$
 F/C_a=1-a/z+O(a^{3+\epsilon/4}).
$$
The sum of actual numbers flagged in this position along the piece is at most $F$. It can miss only rows also flagged in another position over the whole piece, since each flagged row leaves once. Applying (1) to each pair of failures bounds the missing proportion by $O(a^6)$. The denominators on the piece lie between $C_a(1-O(a^3))$ and $C_a$ by the union bound. Hence the sum of the observed failure fractions equals $F/C_a+O(a^6)$. The sum of their squares is $O(a^6)$ as well. Taking logarithms shows the short piece costs $O(a^{3+\epsilon/4})$ in absolute log error, including the error in replacing $\log(a/z)$ by $-(1-a/z)$. Summing over groups in each dyadic block and then over blocks proves (2).

## 6. What this removes from the endpoint reconstruction

In [the ten-position product](fine.md#6-a-product-for-the-original-search-starting-without-prime-labels) include any deterministic boundary $b_0\le B=o(1)$ before the stopping point, splitting an existing interval if necessary. Replace every factor through $B$ by its predicted rate, keeping the later empirical rates on the actual surviving lists. Equation (2) changes the product by a multiplicative factor tending to one in probability, also when a later factor is zero. Since the full scaled product is tight by that argument, this costs $o_{\Pr}(1)$ in absolute error. Using $b_0=L^{\alpha-1}$ and $V(x)$ there, the new deterministic initial multiplier satisfies
$$
 n_R V(x)(b_0/B)^{10}\sim 2 C_{10}t^2 e^{-10\gamma_E}B^{-10}.
$$

The estimate concerns the arithmetic of the original lists. It gives no way of identifying the rows on later lists from the scalar multiplier alone. Its proof stops at an exponent tending to zero. At a fixed positive exponent the list need no longer be large enough for these individual-scale relative errors to vanish. The final distribution and the calibration of later survival rates remain open.

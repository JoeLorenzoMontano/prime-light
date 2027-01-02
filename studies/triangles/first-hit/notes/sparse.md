# Transport with a bounded expected number of swaps

**Proof draft for review.** The [band construction](bands.md) displaces entire annuli. At the cost of letting the permutation depend on the step through divisor tests, one can move only a bounded expected number of pairs, keep the initial screen unchanged at **every** lattice site, and get the same genuine Poisson limit in a fixed observation window. This does not prove the original law. It shows how few changes can matter and gives a quantitative obstruction for rules using much less step information.

## 1. Sparse permutation

Use the prime scales, vector $P$, band width $w=\lfloor D/\sqrt L\rfloor$, index $i(Z)$ and radii $R(s)$ of [bands §1](bands.md#1-an-involution-and-two-conditional-limits), with $k=4q+2$ at fixed depth, $L=\log S^2$ and $D=L^{k/2}$. Fix a time horizon $T>0$ before taking $S$ large. Use two screens.

* The early screen is the one from [the rank calculation](clock.md#1-statements). Take $y=\exp(L/u)$ for any permitted $u$ and $m=L^k V(y)/C_k\to\infty$, $m=L^{o(1)}$. Demand all the size, step exclusion, distinctness and small-divisor tests.
* A stronger screen also excludes every prime divisor through $S^{1/10}$. Eventually this includes all early tests. Both screens retain every genuine start in the two regions below for large $S$, since all readings there exceed $h$. In both cases, each start uses its actual ten readings when $k=10$, and the corresponding actual list at other depths.

Write $B$ for $B_{R(T+1)}$ with $B_w$ omitted. At large scales the sets $B$ and $\phi(B)$ are disjoint, where $\phi(Z)=Z+i(Z)P$ on $B$. The construction uses two lists.

1. The early survivors $v_i$ of $B$ in ordinary radius order, breaking ties lexicographically.
2. The early survivors $z_i$ of $\phi(B)$ ordered by the **display coordinates** $\phi^{-1}(z_i)$ in the same manner.

Match equal ranks through the end of the shorter list. Swap $v_i$ and $z_i$ if at least one passes the stronger screen. Leave every other site alone. This is one involution, with no tests above the stronger cutoff. It preserves the early survival indicator at every site. In particular the original early list, including the rank at every radius, is completely unchanged.

Let $M$ be the number of swaps. Then

$$
 \sup_P\mathbb E_h M=O_{q,T}(1). \tag{1}
$$

Indeed $M$ is at most the two strong counts combined. The [one-start upper sieve](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) through $S^{1/10}$ bounds survival at each actual start by $O_q(L^{-k}W(\Delta))$. The proof needs only that the tested arguments have norms comparable with $S^2$, which holds here. The weight has bounded average on $B$ by [RADIUS §3](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) and on $\phi(B)$ uniformly in $P$ by [bands §7](bands.md#7-bands-can-approach-the-search-radius-in-size). Extend the last partial band to a full one in this upper bound. There are $O_{q,T}(D^2)$ starts on each side and $D^2=L^k$. This proves (1). The bound can be large and is independent of $S$. The same argument gives bounded fixed moments by using the tuple upper sieve, handling center sharing as in bands §4.

## 2. Why the genuine law survives transport

The genuine hit counts after the swaps, at all fixed finite collections of times in $[0,T]$, have the joint limits of a rate-one Poisson process. This holds both for a typical fixed vector varying the scale and a typical fixed scale varying the vector, in the conditional-in-probability sense of [bands §1](bands.md#1-an-involution-and-two-conditional-limits). The same assertion holds on the original early-list rank clock $i/m$.

To prove it, let $A_0(s),A_1(s)$ count the two early lists up to display time $s$. On $[0,T+1]$,

$$
 \sup_s|A_b(s)/m-s|\ \longrightarrow\ 0
 \quad\text{in probability},\qquad b=0,1.
$$

This follows from the [clock estimate](clock.md) and [bands §5](bands.md#5-retaining-the-actual-early-list) at fixed times by a finite mesh and monotonicity. Dropping $B_w$ costs a vanishing fraction, by comparison with any positive fixed time. In fact the probability of **any** early survivor there tends to zero, since the one-start bound at cutoff $y$ gives expectation $O_q(w^2/(\log y)^k)=O_q(m/L)$. Here the same upper sieve is truncated at $y\le S^{1/10}$ and the average weight is bounded. These unconditional negligibility statements transfer to conditional probabilities in both directions by Markov.

Write $G_1(s)$ for the genuine count in the second list and $G'(s)$ for the count displayed in the original region after the sparse swaps. At every matched rank the final indicator equals the second indicator, since unswapped matched pairs both fail the stronger test. For any $0<\eta<1/2$, with probability tending to one, all ranks through $A_0(T)$ are matched. Up to the negligible inner band we have simultaneously

$$
 G_1((s-\eta)_+)\le G'(s)\le G_1(s+\eta)
 \qquad (0\le s\le T).
$$

Indeed the list counts differ from $ms$ by less than $\eta m/3$ throughout the interval on a good event. The second list has the genuine limit by bands. Apply this sandwich at the finitely many endpoints and let $\eta\downarrow0$. The argument applies to ranks $\lfloor sm\rfloor$ in place of $A_0(s)$ as well. In either conditioning the first-radius tail converges uniformly on $[0,T]$ by monotonicity and a finite mesh. In particular even given **the entire original early list and every unmodified hit**, the new law averaged over the independent vector is asymptotically the same in the mean absolute conditional-probability sense, by conditioning first on the full scale.

The construction chooses a permutation for each fixed horizon $T$. No assertion of a universally bounded number of swaps over an infinite observation interval is intended.

## 3. How much information can a sparse rule use?

Consider any rule selecting $K$ sites from $B\cup\phi(B)$, with multiplicity ignored. If the rule uses only $P$ and external randomness jointly independent of the step, then

$$
 \Pr(\text{any selected site is genuine})\ll_{q,T}
 \sqrt{\mathbb E K/D^2}. \tag{2}
$$

In fact, conditional on the independent choices, apply the one-start bound and Cauchy–Schwarz using the bounded mean square of $W(\Delta)$ on the two lists of **all** sites. This also bounds the probability of encountering a strong survivor. It follows that moving $o(D^2)$ sites in expectation by an independent rule cannot change any first-radius probability by more than $o(1)$. The sparse rule above uses the actual step in an essential way.

There is a stronger obstruction for a rule allowed to know the step modulo one integer. Fix $\eta>0$ and allow $P$ and independent randomness to specify any modulus $1\le Q\le S^{1-\eta}$ **before** learning $H$. The selected set can then depend arbitrarily on the two coordinates of $H$ modulo $Q$. If $K\le K_0$ always, then

$$
 \Pr(\text{any selected site is genuine})
 \ll_{q,\eta,T} K_0\, L^{-k}(\log L)^{A_q} \tag{3}
$$

for a fixed $A_q$. The same estimate applies to selecting strong survivors. No equidistribution of the prime steps at such a large modulus is required.

To see this, fix all external randomness and a residue class. Write $H=H_0+QH'$. For one selected start the [step sieve square](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) in a translated square of side $O(S/Q)$ applies through $(S/Q)^{1/10}$ on split primes away from $Q\Delta$. Indeed $Q$ is invertible there, and the step plus the $k$ readings forbid exactly $k+1$ residues per split coordinate away from the fixed exceptions. The proof bounds the count in this class by

$$
 \ll_{q,\eta}(S/Q)^2 L^{-(k+1)}
 \prod_{p\mid Q\Delta}(1+C_q/p).
$$

The last product is $O_q((\log L)^{A_q})$ uniformly, since $Q|\Delta|\le S^{O_q(1)}$. Split at $\log S$ and use Mertens below it and the number of large prime divisors above it. Sum over at most $K_0$ choices in each of $Q^2$ classes, then divide by the number of eligible scales $\asymp S^2/L$. This proves (3). In particular a bounded expected number of selected sites still gives vanishing probability by truncating at $K_0=\lceil L^{k/2}\rceil$.

For the actual matched swap rule, the probability that a genuine hit is carried **into** $B_{R(T)}$ tends to $1-e^{-T}$. Every displayed hit there outside the negligible inner band and unmatched ranks comes from a genuine second-list hit that provokes an actual swap. Consequently no bounded-mean list based only on this modular information can locate the incoming genuine hits with positive limiting probability. This last assertion concerns the displaced search, independently of whether any hit occurs at the original location.

## 4. A test of the unchanged search

Let $J_s$ be the ranks through $A_0(s)$ matched in the two lists. For each such rank put $x_i$ and $y_i$ equal to the two genuine indicators before permutation. Retain for comparison only ranks selected for swapping, since all other pairs have $x_i=y_i=0$. At all compared ranks except $i$, count $a_i$ pairs of type $(1,0)$, $b_i$ of type $(0,1)$ and $c_i$ of type $(1,1)$. Use the weight

$$
 w_i=\frac{\mathbf 1_{c_i=0}}{(a_i+b_i+1)\binom{a_i+b_i}{a_i}} .
$$

It is invariant under reversing every other pair simultaneously. Define $D_s=\sum_{i\in J_s}(y_i-x_i)w_i$, summing only swapped ranks. Then

$$
 \Pr\{R_*>R(s)\}=e^{-s}+\mathbb E D_s+o(1) \qquad (0\le s\le T). \tag{4}
$$

Indeed interpolate the no-hit product as $\prod_i(1-(1-u)x_i-u y_i)$ between $u=0$ and $u=1$. Integrate the derivative. The leave-one-out integral is zero for $c_i>0$ and otherwise is $\int_0^1u^{a_i}(1-u)^{b_i}\,du=w_i$. Thus $D_s$ is the difference of the two empty indicators on matched ranks. Unmatched early ranks and the omitted inner band cost $o(1)$ uniformly through $T$ by §2.

Equation (4) is an exact reformulation up to the displayed asymptotic error. It gives a paired diagnostic. Vanishing bias remains open. Its ingredients are a bounded expected number of candidate pairs and the direction of one marked pair at a time. The weights can still encode high-order dependence. The individual signed terms may cancel. Bounding the chance that the two lists differ is too strong because they can produce independent Poisson counts even if both marginal laws are correct.

The [finite checker](../checks/check_sparse.py) exhausts small nested-screen lists and the signed identity. [Output](../checks/check_sparse.txt). It does not test the asymptotic sieve estimates.

# Two ways to estimate the ordered law from a random test

**Analytic proof draft for review.** Use the [actual prime scales](../README.md#definition-and-conjecture) and the unchanged half-square. Write A_β for the ordered list of rows surviving the exponent β, including the required distinctness and size tests. Set A=A_{1/3}, G=A_{1/2} and σ=S^{-1/100}. All bounds below are uniform in 0<t≤T, with constants depending on fixed depth and T. They use the [two-mark bound](two-marks.md) (1) and the [original tuple sieve](../prior/RADIUS.md). No limiting distribution of G is assumed.

## 1. One center and a second screen before its mark

Let C be the distinct centers of A, ordered by the first place they occur. Let f be any [0,1]-valued function of the whole ordered list, including its empty value. Draw a single uniform x in C if C is nonempty. Start with f(A). If there is no draw, or x has a prime reading, return this value.

Otherwise determine the smaller factor of the sampled semiprime and its mark s. For 0<η≤1/6 set

    β=max(1/3,s−η),   B=A_β,   B′=B with every row using x removed.

Return

    Z=f(A)+|C| (f(B′)−f(B)).

This second screen is strictly below s, even for a square. It is enough to apply it to rows already in A. One extra prime or semiprime classification is used in addition to the screens. The return value can be signed.

Uniformly over all such f,

    |E Z−E f(G)| ≪ t²(η+σ).

For every fixed r≥1, E|Z−f(A)|^r ≪_r t². In particular the variance stays bounded as η decreases. For η≥σ and 0<v<1/6, the probability of needing a second screen at exponent ≥1/2−v is O(t²v).

Proof. For each step delete all composite centers in increasing order of their marks, breaking ties by the fixed center order. Deleting a center always deletes every remaining row using it, possibly none. The sum of the changes in f equals f(G)−f(A). The conditional mean of the randomized increment adds one analogous change for every composite center, evaluated just after screening through β instead. The two changes for x agree unless a preceding center in the deletion order has mark in (β,s], within η of s. Their difference in absolute value is at most two. Thus the conditional bias is at most twice the number of ordered pairs of distinct centers whose marks differ by at most η. Section 6 of the two-mark note bounds its expectation. This argument includes equal marks and square readings. The estimate |Z−f(A)|≤|C|≤k|A| and the upper sieve for every fixed factorial moment of |A| prove the moment assertion. Each rough reading passes the small tests in that sieve. For the last assertion there is no such screen if v<η. Otherwise some reading in A has mark ≥1/2−v. The one-mark annulus estimate, enlarged to width 2v for v<1/12, gives O(t²(v+S^{-1/3}))=O(t²v). The argument there applies to every fixed depth by replacing ten by k in the tuple count. For larger v use E|A|≪t².

In particular the expectation of a random signed measure on the complete ordered configuration space is within O(t²(η+σ)) in total variation of the original law. Setting η=σ gives vanishing error without increasing the number of probes. The estimator itself is not a sample with that law.

## 2. Independent random cutoff for the first radius

For j≥0 set ε_j=2^{-j}/6 and β_j=1/2−ε_j. Let R_j be the ordinary one-row correction in the [endpoint note](../endpoint/README.md) with a coupled choice of the failed center. When a surviving first row is false, choose the first higher screen β_i at which it disappears and among the failing readings at that level take the first in fixed index order. If no higher screen removes it, its only failures are prime squares and we take the first square. One can use exact integer power comparisons after factoring the composite readings in this row. All earlier and later row comparisons still use the ordinary radius order.

For a fixed 1<α<2, draw an integer J≥0 independently of the prime scale with probabilities q_j=(1−2^{-α})2^{-αj}. Take N largest with ε_N≥σ, so σ≤ε_N<2σ for large S. Let R_{−1}=∞. For any 0≤f≤1 on the capped radii return f(∞) if J>N, otherwise return

    Y=f(∞)+(f(R_J)−f(R_{J−1}))/q_J.

Only one row needs full inspection after the screens at β_J and β_{J−1} (just β_0 for J=0). If the coarser first row survives the finer screen, the two first rows agree. Otherwise the coarser first row first fails at the finer screen. The sieve results at that row identify the prescribed failed center without a full test. Empty lists are harmless.

Writing R_* for the true first radius with infinity beyond the cap, we have

    sup_f |E Y−E f(R_*)| ≪ t²σ²,      E|Y−f(∞)|² ≪_α t².

The independent draw uses screens within v of 1/2 with probability O_α(v^α). In particular the expected reciprocal distance of the finest screen from 1/2 is bounded independently of S. These are statements about exponent choices, not runtime.

Proof. The conditional expectation over J telescopes exactly to f(R_N). The one-row bound at N gives the bias. For 1≤j≤N the event R_j≠R_{j−1} requires at least two marked centers in (β_{j−1},1/2], since otherwise both estimates are correct. Its probability is O(t²ε_{j−1}²). For j=0 use P(A nonempty)≪t². The second moment after subtracting f(∞) is bounded by the sum of these probabilities divided by q_j, which converges for α<2. The cutoff tail follows directly from the geometric probabilities, giving the reciprocal estimate for α>1.

The same argument works for the first row itself, including its coordinates, because one bad center or none leaves the exact first row after the correction. One draw is generally signed. Uniform mean-square control concerns repeated independent draws.

A limiting formulation needs only fixed, nonterminal exponents. If each E f(R_j) has a limit as S→∞ for a bounded statistic of the rescaled radius, then E f(R_*) has a limit and its value is the absolutely convergent sum of the limiting adjacent differences plus f(∞). The geometric truncation error at level j is O(t²4^{-j}) in the iterated limit. This does not determine those expectations.

## 3. An improvement for distinct false rows and a test without extra probes

An error of the deterministic one-row correction requires two distinct rows. Choose the actual failed center of the first and a composite center of the first row remaining after deletion. These centers are distinct. In the proof of the two-mark bound restrict to two distinct starts. If the starts share no center the contribution is O(t⁴(ε+σ)²). Otherwise the configuration lemma in RADIUS §2 gives M≥k+4, and the contribution is O(t²L^{-4}(ε+σ)²). The inert exception there is absorbed even by the latter term. Thus

    P(R_corrected≠R_*) ≪ (t⁴+t²L^{-4})(ε+σ)².

This does not give the same t dependence for the signed first-row estimate. Two different failures within one row can cause an error in that estimate.

For the uncorrected first two rows being false, a common bad center is possible. The probability of two rows sharing any center is O(t²L^{-4}) by the same tuple sieve through a small power, without imposing either mark. It follows that

    P(|G|≥1) ≥ P(|A_{1/2−ε}|≥2) − O((t⁴+t²L^{-4})(ε+σ)²+t²L^{-4}).

Consequently at fixed t a sufficient condition for positive lower limiting genuine coverage is

    limsup_{ε↓0} ε^{-2} liminf_{S→∞} P(|A_{1/2−ε}|≥2)=∞.

This uses no probes after each screen. It can apply to putative survivor probabilities of order ε^{3/2}, where the earlier linear-error criterion based on any survivor alone need not give a conclusion. Establishing such a lower bound remains open.

## 4. Windows selected from candidate coordinates

A consequence of retaining the fixed-tuple bound is that the intervals in the two-mark test may be chosen after viewing any fixed number d of the first cube-root survivor coordinates. For example, using only these coordinates, their order, fixed global parameters and independent random coins, choose two different centers among these rows and two windows of lengths at most u,v. If fewer rows occur, allow an explicit end-of-list flag. Then

    P(both selected centers have marks in their respective windows)
       ≪_{q,T,d} t²(u+σ)(v+σ).

In fact this holds for two preassigned windows per observed list and the count of all ordered pairs among its centers in the windows. To prove it, condition on the independent coins. Enumerate all possible observed lists of j≤d distinct starts, applying the fixed-tuple proof with M≤kd and discarding the requirement that the listed rows be the first ones or the exact complete list. For each such tuple the rule has already fixed the windows. The sum of W(Δ)L^{-M} is O_{q,T,d}(t²) over each j by RADIUS §§2–3, and the inert exceptions cost a negligible power after summation. The end-of-list flag only doubles the bound. The same proof applies to observing the first d rows through any fixed screen of exponent ≥1/3, because all the observed rows satisfy the necessary cube-root tests.

For a rule using the whole cube-root list without a length cap, add O_{q,T,h}(t²/d^h) for any fixed h via the bounded moments of its length. In particular no such rule can place a marked pair in intervals of vanishing lengths with nonvanishing limiting probability. The exact finite-scale constants in the main bound depend on d. The statement concerns geometry alone. Supplying the step H or the numerical readings to the rule would invalidate the interval selection argument.

## 5. Variance for a single radius

The [pointwise error estimate](local.md) refines §2. For $g(r)=f(r)-f(\infty)$ it gives

$$
 \mathbb E|Y-f(\infty)|^2
 \ll_{\alpha,q,T} \sum_{1\le r\le R}\frac{r}{D^2}|g(r)|^2,\qquad D^2=L^k.
$$

For $j\ge1$ compare each of $R_j,R_{j-1}$ to the exact radius and apply $|g(x)-g(y)|^2\le2(|g(x)|^2+|g(y)|^2)$ on mismatches. Use (1) of the pointwise estimate at both endpoints. The sum of $(\epsilon_{j-1}+\sigma)^2/q_j$ from $j=1$ to $N$ is bounded since $\alpha<2$ and $\epsilon_N\ge\sigma$. For $j=0$ use (2) of that estimate. Thus a single-radius indicator has second moment $O(r/D^2)$ and absolute bias $O((r/D^2)(r^2/D^2+L^{-4})\sigma^2)$ by telescoping to $R_N$.

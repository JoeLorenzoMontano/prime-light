# Reconstructing genuine counts one divisor interval at a time

**Proof draft for review.** Fix the original grid and the original prime scales. At any intermediate screen, sample one reading of one survivor. Ask if that reading will fail in the next short divisor interval. These probabilities, conditioned only on the current number of survivors, suffice to propagate the **whole marginal count distribution** to the genuine endpoint with an error tending to zero. The probe can stop strictly before the endpoint. No Markov or independent-thinning hypothesis on the true search is made.

For the first radius alone there is a different test. Sample a surviving row after independent thinning has left no other row. An upper bound on the next failure probability in this experiment gives a lower bound on genuine coverage. A local calibration would imply the first-radius conjecture without assumptions on genuine means, pairs or higher counts. The calibration is open.

## 1. Marginal count reconstruction

Use the [original prime scales](../README.md#definition-and-conjecture) at fixed $k=4q+2$, $L=\log S^2$, $R(s)=\lfloor L^{k/2}\sqrt{s/(2C_k)}\rfloor$ and $0<s\le T$. Fix $0<a<1/2$. For $a\le b\le1/2$ let $N_b$ count rows through $R(s)$ satisfying all original exclusions with no prime divisor at most $n^b$ at each reading $n$. Thus $X=N_{1/2}$ is the genuine count. Take a mesh

$$
 a=b_0<b_1<\cdots<b_m=1/2-\epsilon,\qquad
 h_i=b_{i+1}-b_i,\qquad H_*=\max_i h_i.
$$

The endpoints may include $\epsilon=0$, but this is unnecessary. Write $N_i$ for $N_{b_i}$ when using indices. Given $N_i=n\ge1$, sample one of the $kn$ positions uniformly. Let $p_i(n)$ be the probability that its reading $v$ has a prime divisor in $(v^{b_i},v^{b_{i+1}}]$. For null conditioning events use zero.

Start a synthetic count at the true distribution of $N_0$. On each interval decrease a positive count $n$ by **one** with probability

$$
 \min(1,kn p_i(n)),
$$

otherwise leave it unchanged. For its final count $Y$,

$$
 \limsup_{S\to\infty}d_{\rm TV}(\mathcal L(Y),\mathcal L(X))
 \ll_{a,q,T} s\left(\epsilon+\sum_i h_i^2\right). \tag{1}
$$

Here and below take $S$ large first at each fixed finite mesh. Stopping the calculation on initial counts exceeding $M$ and assigning them any output costs at most an additional $O_{a,q,T,j}(s/M^j)$ for every fixed positive integer $j$. This reconstruction requires the initial count distribution and the conditional probe rates. Measuring these rates still requires identifying the current count at each step.

**Proof from the divisor estimates.** Let $B_i$ count flagged positions among the $kN_i$ positions and put $D_i=N_i-N_{i+1}$. Then $D_i\le B_i$, and $D_i=0$ if and only if $B_i=0$. Replacing the true transition by a drop of one exactly when $B_i>0$ costs at most $\Pr(B_i\ge2)$ after averaging over the true input law. Given $N_i=n$, the new drop probability differs from $\min(1,\mathbb E[B_i\mid N_i=n])$ by at most $\mathbb E[(B_i-1)_+\mid N_i=n]$. The combined error is at most $2\mathbb E\binom{B_i}2$. Transition kernels contract total variation, so these errors add over the mesh. The true process need not be Markov to propagate its single-time marginals using its conditional one-step probabilities. The endpoint tail costs at most the expected number of positions lost in the remaining interval. Section 2 gives

$$
 \limsup_{S\to\infty}\mathbb E B_i\ll_{a,q,T}s h_i,\qquad
 \limsup_{S\to\infty}\mathbb E\binom{B_i}2\ll_{a,q,T}s h_i^2. \tag{2}
$$

For the count cap, all fixed positive moments of $N_a$ are $O_{a,q,T,j}(s)$ by the [step upper sieve](../prior/RADIUS.md#2-a-bound-for-multiple-successes), using support $S^{\min(a,1/10)}$ since every reading exceeds $S^2$. This proves (1). The same argument propagates a finite vector of counts in disjoint radial intervals. Given the vector, probe a uniformly chosen reading and record the interval of its row. Use the corresponding expected losses to distribute the one drop, proportionally when their sum exceeds one. The extra clipping error is still at most $\mathbb E[(B_i-1)_+]$ after averaging. In this vector version dropping a single row when several are flagged may require choosing one according to the flags. A direct justification gives the same bound by comparing the true vector drop law first with a kernel which chooses a flagged position uniformly whenever $B_i>0$.

## 2. Two marks from any fixed positive starting exponent

For (2) give each nonprime reading its **least** prime divisor mark $\log p/\log v$. Only readings in the initial survivors are needed. Two different positions in one row have different centers. Two rows sharing a center survive together with total expected pair count $o(1)$ summed over the box, by the [component estimate](../prior/RADIUS.md#shared-centers) and the preceding upper sieve. Thus marks may be counted by distinct centers in (2). The [two-mark calculation](two-marks.md) proves the result for $a\ge1/3$. Here are the changes for general fixed $a$ and fixed intervals of positive width. For the iterated limits it suffices to use fixed intervals. We retain the block-counting errors for a finite mesh below.

* Inert primes $p>S^{2a}$ dividing a norm divide the whole element. For a fixed position the number of steps is $O((1+S/p)^2)$, and $p\ll S$. Summation and division by $\asymp S^2/L$ scales gives $O(LS^{-2a})$, negligible even with all polynomial-in-$L$ choices of rows. Exclude the ramified prime as well.
* For one split prime $p\le12S$, fix either generator $\pi$ above it and put $E=\pi u$. The variable $u$ ranges over a square of side $O(S/\sqrt p)$ in the maximal order and determines the step. Sieve the step and the $k$ readings on regular split primes through $S^{a/100}$ away from the cleared center differences. In each field coordinate the image of $u$ is subject to $k+1$ distinct forbidden roots, including zero. These exclusions are necessary because the step is prime and all readings passed the initial test. The [sieve square](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) bounds the count by $O_{a,q}(S^2 W(\Delta)/(p L^{k+1}))$ with its usual exceptional weight. The square has side at least a constant times $\sqrt S$, enough for the remainder. An interval of mark width $h$ allows $O(1+Lh)$ dyadic prime blocks and the reciprocal sum is $O_a(h+1/L)$. Dividing by the scale count and summing the sites proves the first estimate in (2).
* For two different marked centers, take the smaller factor $p$ first and use $E_1=\pi u$, $E_2=xy$ and the congruence in [two marks §2](two-marks.md#2-fix-one-divisor-and-change-variables). Here $N(x)$ is the least prime divisor of $N(E_2)$. The cofactors $u,y$ can be composite. Their norms still avoid every prime through $S^{2a}$, which is enough for every local test in [§4](two-marks.md#4-sieve-the-remaining-variables). In a block $P\le N(x)<2P$, the lengths $X_0=\sqrt P$, $Y_0=S/X_0$ are both $\gg\sqrt p\gg S^a$, since $p\le N(x)\le12S$. Take full boxes at these lengths and the sieve support $d_0=\lfloor S^{a/100}\rfloor$. The completion and spacing argument of [§3](two-marks.md#3-distribution-in-small-residue-classes) uses only $X_0,Y_0\gg\sqrt p$ and lengths divided by $d_0^2$ growing by a fixed power. In (4) of that note the error relative to $X_0^2Y_0^2/p$ is $O(d_0^{10}p^{-1/4})=O(S^{-2a/5})$, absorbed with all fixed logarithmic factors.
* For $M'$ distinct reading centers, the resulting bound per fixed $\pi$ and block is $O_{a,q}(S^2W(\Delta)/(pL^{M'+2}))$. Each mark allows $O(1+Lh)$ blocks as above. Normalization and the component sum give $O_{a,q,T}(s(h+1/L)^2)+o(1)$. Fixed intervals suffice, so the narrower box covering of the earlier note is unnecessary.

These estimates also apply at the omitted last interval. At a zero width use the actual zero count. The proof uses no claim of independence across intervals.

**A mesh that can grow with the scale.** For fixed $a,q,T$ retain the $1/L$ terms from the block counts. Distinct-center pairs cost $O_{a,q,T}(s(h_i+1/L)^2)$ per interval. The contribution of shared-center pairs summed over all intervals costs $O_{a,q,T}(sL^{-4})$ since both positions share the same reading and can be flagged together at most once. Bound the number of such pairs by the initial survivors, using the factor $L^{-4}$ for two starts sharing a center. The inert events summed over all rows also contribute at most once per position or pair and are negligible. The final omitted interval costs $O_{a,q,T}(s(\epsilon+1/L))$ by the one-mark estimate. Consequently

$$
 d_{\rm TV}(\mathcal L(Y),\mathcal L(X))
 \ll_{a,q,T}s\left(\epsilon+\sum_i h_i^2+L^{-1}+mL^{-2}\right).
$$

Taking $m$ comparable to $L$ with equal spacing and the last interval omitted gives $O_{a,q,T}(s/L)$ for the propagation error. This assumes exact input probabilities at every interval. It gives no bound for errors incurred when estimating them from data.

## 3. A scalar test for the original first radius

Choose any nondecreasing, locally Lipschitz function $\alpha:(0,1/2]\to(0,1]$ with $\alpha(1/2)=1$, and put $\alpha_i=\alpha(b_i)$. This function specifies independent auxiliary coin probabilities and need not describe prime frequencies. Use the following probe, separately at every mesh interval.

1. Sample uniformly from all pairs of scale and surviving row at $b_i$ in the original box. This weights each scale proportionally to $N_i$.
2. Independently select each **other** survivor at that scale with probability $\alpha_{i+1}$. Condition on none being selected.
3. Probe one uniformly chosen position of the sampled row for a divisor in the interval as in §1.

Write $q_i$ for $k$ times the conditional probability of a flag and set it to zero if the conditioning event has zero mass. The proposed local benchmark is the deterministic number

$$
 c_i=1-\alpha_i/\alpha_{i+1}.
$$

There are no genuine prime tests in this comparison when $\epsilon>0$. It uses the divisor history of other rows only through their survival at the start of the interval. The conditioning can be implemented by weights $(1-\alpha_{i+1})^{N_i-1}$ per row.

Put $G_b(u)=\mathbb E(1-u)^{N_b}$ with $0^0=1$. The following one-sided bounds hold, with $x_+=\max(x,0)$ and either choice of sign.

$$
 \limsup_{S\to\infty}
 \left[\pm\big(\Pr(X=0)-G_a(\alpha(a))\big)
 -\sum_i\big(\pm(q_i-c_i)\big)_+\right]
 \ \ll_{a,q,T,\alpha}\ s\left(\epsilon+\sum_i h_i^2\right)
       +1-\alpha(1/2-\epsilon). \tag{3}
$$

Thus excess failure only enters the upper bound on the empty probability. A local estimate on one marked reading after random thinning can give a lower bound on genuine coverage even with no estimate for the genuine pair count.

**Proof.** Write $z=1-\alpha_{i+1}$ within one interval. For $B_i=0,1$ the change in $z^{N_i}$ when the interval's failures are removed is exactly $\alpha_{i+1}B_i z^{N_i-1}$. Use zero for a product with $N_i=0$. Otherwise the error is at most $1+B_i\le3\binom{B_i}2$. Taking expectations gives the linear term $\alpha_{i+1} q_i\mathbb E[N_i z^{N_i-1}]$ by the three sampling steps, even when the conditioning mass is zero. Changing the thinning probability at fixed $N_i$ from $\alpha_{i+1}$ to $\alpha_i$ adds instead

$$
 \alpha_{i+1}c_i\mathbb E[N_i z^{N_i-1}]
   +O\left((\alpha_{i+1}-\alpha_i)^2\mathbb E N_i^2\right)
$$

by Taylor's formula. Subtract the two changes and telescope in $i$. Each coefficient $\alpha_{i+1}\mathbb E[N_i z^{N_i-1}]$ is the probability of selecting exactly one survivor, hence at most one. This also explains why the test can be performed by conditioning a uniformly sampled scale on selecting exactly one row and probing that row. Apply (2), the moment bound and Lipschitz continuity on $[a,1/2]$. The last unscreened interval costs $O_{a,q,T}(s\epsilon)$ in the limit and the final auxiliary thinning misses an occupied box with probability at most $1-\alpha_m$. This proves (3).

## 4. Consequences and open inputs

For the limit statements in this section write $\mathcal E_\pm(a,s,\alpha)$ for the limit superior of $\sum_i(\pm(q_i-c_i))_+$ as $S\to\infty$ first, then along uniform partitions of $[a,1/2]$ into $m+1$ pieces with the last piece omitted and $m\to\infty$.

**Positive coverage.** For each fixed $s>0$ there exists a sufficiently small fixed $a>0$ with $\liminf\Pr(N_a>0)>1/2$, by the early estimate below. It suffices that at one such $a$ there is any finite $C>0$ such that, with $\alpha(b)=\exp(-C(1/2-b))$, we have $\mathcal E_+(a,s,\alpha)=0$. In particular the local upper bound $q_i\le C h_i$ in the large-shell limit on each fixed mesh suffices, since $c_i=1-e^{-C h_i}$. Then (3) gives

$$
 \liminf_{S\to\infty}\Pr(X>0)
 \ge \exp(-C(1/2-a))\liminf_{S\to\infty}\Pr(N_a>0)>0.
$$

The constant $C$ need not be sharp. The missing input here is control of the **conditional** rate. The unconditional bound in (2) provides no lower bound for the mass of the conditioning event as the endpoint is approached.

**First-radius law.** Choose a schedule with
$\alpha(a)\sim(e^{\gamma_E}a)^k$ as $a\downarrow0$, where $\gamma_E$ is Euler's constant. If for each fixed $s>0$

$$
 \liminf_{a\downarrow0}\mathcal E_+(a,s,\alpha)=0,
$$

then $\limsup\Pr(X=0)\le e^{-s}$. The corresponding minus test gives $\liminf\Pr(X=0)\ge e^{-s}$. The two tests may use separate schedules and separate sequences of starting exponents. Together they imply the conjecture. On the range $b\ge1/3$ the [independent marked benchmark](marked.md) suggests $\alpha(b)=(1+\log((1-b)/b))^{-k}$. No correctness of this prediction is assumed.

For the early estimate used above, the [clock result](clock.md#1-statements) gives

$$
 (e^{\gamma_E}a)^k N_a\longrightarrow s
 \quad\text{in probability as } S\to\infty\text{ followed by }a\downarrow0.
$$

Indeed at a fixed $a$ replacing $v^a$ by $\exp(aL)$ changes an expected $o(1)$ rows. Apply the one-mark argument of §2 with the first screen at exponent $a/2$ and the possible least divisor in a strip of width $O_a(1/L)$ just below $a$. Failure of the iterated claim would give a sequence $a_j\downarrow0$ with arbitrarily large bad $S_j$ for each $j$. Choose these so large that $\log(1/a_j)=o(\log L_j)$ and that the cutoff error vanishes. Apply the clock result along this sequence with $u=1/a_j$ to obtain a contradiction. Consequently $G_a(\alpha(a))\to e^{-s}$ in the same iterated sense. The claims follow from (3).

**Why local calibration adds information.** The signs are tested on separate short intervals before summation. They cannot be inferred just from the endpoint law. For example, in an abstract nested Poisson process with mean $s/v(b)$ and independent thinning between successive times, let $v$ be strictly increasing with the same endpoints and early asymptotic as $\alpha$. Assign each death a uniformly chosen position. Then $q_i=1-v(b_i)/v(b_{i+1})$ for any auxiliary thinning. Smoothly changing $v$ inside a compact interval with positive slope, while preserving strict increase, leaves the endpoint Poisson law intact but can give strictly positive accumulated defects of either sign. This example is about the test and says nothing against the conjecture for real primes.

The proof of the propagation bound (1) and the comparison (3) uses the sieve estimates in §2 and the linked analytic drafts. Neither proves the required local calibration. The errors in (1) and (3) allow a finer and finer mesh with a fresh large-shell limit at each stage. They are not quantitative instructions on how fine a mesh to choose at a given finite scale.

## 5. A weaker test and a realization with genuine replacement primes

One can eliminate ratios involving rare conditioning events. In every comparison above replace the summand $(\pm(q_i-c_i))_+$ by

$$
 \left(\pm\left(k\Pr(I_i\text{ and flag})-c_i\Pr(I_i)\right)\right)_+ , \tag{4}
$$

where $I_i$ means exactly one row was selected from the original survivors with probability $\alpha_{i+1}$ per row, and one position of that unique row is probed uniformly. Indeed (4) is the original summand multiplied by its exact coefficient $\Pr(I_i)$ from the proof of (3). This version discounts intervals where isolation is rare, with no division by a small probability.

The two joint probabilities in (4) can even use **genuine prime readings** as the selector, keeping the original screen, probe and target count fixed. Here are details for each fixed mesh interval with $0<\alpha_{i+1}<1$. Use $\theta,B,V$ and the common independent vector $P$ of [the replacement calculation](last.md#1-setup-and-a-conditional-estimate). At each surviving site $Z$ choose the first position $(m,r)$ and test it at each of

$$
 M_i=\left\lceil \frac{-\log(1-\alpha_{i+1})}{\theta}\right\rceil
$$

different locations $Z+Bd_{Z,\ell}P$, using distinct rational primes $d_{Z,\ell}\in[L^{k+4},2L^{k+4}]$ for all site and trial labels. Select the row if at least one of these norms is prime. This uses the same $P$ for every row and trial. At $\alpha_{i+1}=1$ select all rows.

To check the assertion, there are $O_{i,q,T}(L^{k+1})$ possible trial labels over the short box, so the primes suffice. Every original survivor passes the small tests through $z=c_0\log L$. Estimate (1) of [the replacement calculation](last.md) applies to these trial lists without any change in its conclusion. In detail the slopes are distinct by the different trial primes, the union over fixed-length lists still costs a polynomial in $L$, and excluding steps with $d_{Z,\ell}\mid N(E)$ costs only $O(L^{-2})$. For the pair estimate (4) there take the moment constant large enough for $O(L^{2k+2})$ pairs. When a position is repeated at two different trial indices, the coefficient of $\delta H$ in that proof is again nonzero. Thus all the needed uniform estimates hold for these enlarged lists.

For any bounded number of surviving rows, [the inclusion-exclusion argument](last.md#4-a-conditional-poisson-approximation-with-nine-genuine-readings-retained) applied to singleton trials gives conditional total variation $o(1)$ from independent probabilities $\theta$, in probability over $H$. Indeed the total mass of the trials is bounded at this fixed mesh. The resulting selection probabilities are $1-(1-\theta)^{M_i}\to\alpha_{i+1}$. Truncate the number of surviving rows using §1, then remove the truncation. Since the probe refers to the original readings and hence is fixed by $H$ and the chosen index, both probabilities in (4) change by $o(1)$ at each interval. No new genuine test of a complete row is required. The selector's purpose is to realize the comparison, and its independence from the original labels in this limit does not establish calibration.

## 6. Finite check

The [checker](../checks/check_flow.py) uses exact rational probabilities on two-position rows over 289 prime scales, with radius three. It verifies the marginal transition bound and the scalar Taylor and flag remainder at each mesh prefix. It includes the endpoint in the finite test so that the target count can be compared directly. [Output](../checks/check_flow.txt). The experiment tests the algebra on a small example. It gives no asymptotic calibration of the probes.

## 7. Replaying the ten-reading search and transferring rates between bands

The [ten-reading replay](../endpoint/flow.py) starts with the 17,685 rows passing exponent 0.475 on the [3,072 archived scales](../third/README.md). It assigns each failed position to its first exclusion interval by exact integer power comparisons. It then performs the marginal calculation in §1, using observed conditional failure frequencies. All meshes here include the endpoint 0.500. The actual empty fraction was $331/3072$, or **10.775%**.

| Equal intervals | Reconstructed empty fraction | Total variation of counts | Bound from observed flag pairs |
|---:|---:|---:|---:|
| 5 | 7.751% | 0.08508 | 3.90755 |
| 25 | 10.121% | 0.02338 | 0.67969 |
| 250 | 10.721% | 0.00247 | 0.06706 |

This is a check on propagation using inputs from the very sample being reconstructed. Multiple failures in one interval are rarer at the finer spacing. The first variation bound exceeds the trivial bound of one.

**A separate transfer check.** Keep the target band's initial count histogram at 0.475, but use only the other band's conditional rates for all later intervals. At a count absent in the source band we set the drop probability to zero. This affected at most 0.049% of the propagated probability mass per interval on average for the 250-step runs. The two caps were chosen in the earlier study to give similar expected counts. The following comparison was designed after those data were available.

| Target band | Scales | Empty in data | Empty using other band's rates, 250 steps | Absolute error | Count variation |
|---|---:|---:|---:|---:|---:|
| 18 | 1,024 | 11.133% | 10.972% | 0.160 percentage points | 0.02242 |
| 19 | 2,048 | 10.596% | 10.668% | 0.072 percentage points | 0.01778 |

The disagreement between the two observed empty fractions alone is 0.537 percentage points. Transfer of **measured** rates here still needs the initial target histogram and all late intervals in the source. Neither replay predicts the result from the prime scale alone.

**What the single-reading benchmark missed.** Using the proposed late schedule $\alpha(b)=(1+\log((1-b)/b))^{-10}$ from §4, the initial thinned empty fraction was 10.899%. On the 250-step mesh, the summed positive and negative parts in (4) were 0.03056 and 0.03136. They largely cancel. This neither demonstrates vanishing one-sided errors nor refutes that limit. Finer meshes on a fixed sample also make local rate estimation noisier. The theory first lets the number of scales grow for each fixed mesh.

Run the script with Python and SymPy from the [endpoint directory](../endpoint/README.md). See [results](../endpoint/flow.txt) for all transfer checks, the isolated-row rates and the remainders. Inputs and arithmetic are verified separately by [the archived replay](../endpoint/score.py). Probabilities in the ten-reading replay use floating point.

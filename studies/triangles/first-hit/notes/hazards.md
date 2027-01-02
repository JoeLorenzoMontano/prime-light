# How the mean and the pair count change as the screen tightens

**Analytic proof draft for review.** A single position in one surviving row measures the loss of mean. The same test with a second surviving row present measures the loss of ordered pairs. The comparison needs no assumed rate curve in the intervening range. It gives two separate targets for the original prime search. Their values remain unknown.

## 1. Two experiments

Use [the original prime scales](../README.md#definition-and-conjecture), $L=\log S^2$, depth $k=4q+2$ and fixed $s>0$ at radius $R=\lfloor L^{k/2}\sqrt{s/(2C_k)}\rfloor$. At exponent $b$ keep the admissible rows in which each reading $v$ has no prime divisor at most $v^b$. Write $A_b$ for their number and $X=A_{1/2}$ for the genuine count. For a fixed integer $r\ge1$ put $M_r(b)=\mathbb E(A_b)_r$, a falling factorial moment. In particular $M_1$ is the mean and $M_2$ counts ordered pairs per scale.

Partition $[a,1/2]$ with $a>0$ fixed. We may omit a last interval of length $\epsilon$. Write $b_i,b_{i+1}$ for successive endpoints used, $h_i=b_{i+1}-b_i$ and $\delta=\max_i h_i$. For each interval perform the following experiment.

* Choose uniformly from all scale and ordered $r$-tuple combinations of distinct rows surviving at $b_i$. Thus scales are weighted by $(A_{b_i})_r$. Choose a uniform position among the $rk$ readings.
* Flag the position if its reading $v$ has any prime factor in $(v^{b_i},v^{b_{i+1}}]$. Let $q_{r,i}$ be $k$ times this flag probability. Use zero if there are no tuples.

Write $H_r=\sum_i q_{r,i}$. For each fixed $a,s,r$ we obtain

$$
 \mathbb E(X)_r=M_r(a)\exp(-rH_r)+o(1). \tag{1}
$$

The error vanishes as $S\to\infty$ at each fixed mesh, followed by $\delta,\epsilon\to0$. This statement is about absolute error, even if the genuine moment tends to zero. It does not suppose the probabilities have limits. For $r=2$ one can always test a position of the first row by order symmetry. The second row only needs to have reached the current screen.

For $r=1$ a bounded sum of conditional failure rates at **one sufficiently early fixed start** would already give a positive lower bound on mean genuine hits. The known second-moment upper bound would then give positive coverage. The missing estimate is an upper bound on that sum independent of how closely we approach $1/2$ in the large-shell limit.

## 2. Finite inequalities

Write $M=M_r(b_i)$, $M'=M_r(b_{i+1})$. Within a tuple let $B$ be the number of flagged positions. Let $F$ and $Q$ be the expected sums over the tuples on a scale of $B$ and $\binom B2$ respectively. Then $F=r q_{r,i}M$. The elementary inequality $B-\binom B2\le\mathbf1_{B>0}\le B$ gives

$$
 \max(0,M-F)\le M'\le M-F+Q. \tag{2}
$$

In [Probe.lean](../../lean/Probe.lean) this sandwich and the iteration of the clipped lower estimate are verified after clearing denominators. The input list contains one nonnegative flag count per tuple. No arithmetic estimate or limit is part of that file.

With $x=rq_{r,i}$, we also have

$$
 |M'-M e^{-x}|\le\max(Q,Mx^2/2). \tag{3}
$$

Indeed $M'-(M-F)$ lies between zero and $Q$, and $M(e^{-x}-1+x)$ lies between zero and $Mx^2/2$. Starting from $M_r(a)$, multiply the estimate and its previous error allowance by $e^{-x}$ at each step, then add the right side of (3) to the allowance. These formulas hold exactly for every sample, with all sums divided by the same number of scales. They also work on raw totals.

## 3. Why the errors vanish

Use the [one- and two-mark estimates](flow.md#2-two-marks-from-any-fixed-positive-starting-exponent). At fixed $a,s,r$ and a fixed mesh they give

$$
 F_i\ll h_i+o(1),\qquad Q_i\ll h_i^2+o(1)
$$

in the large-shell limit. Here is why adding the other rows of the tuple is harmless. All pass the screen at $a$. Retain one reading at each distinct center, keeping the one or two designated positions when their centers differ. For $m$ distinct centers the single marked split-ideal argument needs $m+1$ small-prime tests including the step. The two-mark version needs $m+2$. These are bounded by $rk+2$. The same sieve and completion apply with constants depending on $a,k,r$. The [component sum](../prior/RADIUS.md#shared-centers) bounds the remaining tuple weights $\sum W(\Delta)L^{-m}$ by a constant. Tuples containing any shared center already have total expected count $O(L^{-4})$ by the ordinary upper sieve on the initial survivors. They contribute $o(1)$ even when two flagged positions use the same center. The discarded inert cases cost a negative power of $S$ up to fixed powers of $L$. The omitted last interval costs $O(\epsilon)+o(1)$ by the single mark bound. All these statements concern fixed positive widths before the limit.

There is no assumed lower bound on $M$. For $M\ge\tau>0$, $Mx^2=F_i^2/M\le F_i^2/\tau$. For $M<\tau$ use $x\le rk$ and $F_i\le rk(M-M')$. Monotonicity makes the sum of $Mx^2$ over this final part at most $(rk)^2\tau$. Summing (3), using $\sum h_i^2\le\delta/2$ and taking $\tau=\sqrt\delta$ proves (1) with limiting error $O_{a,s,k,r}(\epsilon+\sqrt\delta)$.

## 4. Two quantitative targets, and what they would establish

For $a$ sufficiently small put $p(a)=(e^{\gamma_E}a)^k$. The [early block comparison](early.md#2-marking-one-position-in-a-fixed-tuple), without a mark and at each fixed order $r$, gives
$M_r(a)=(s/p(a))^r(1+o(1))$ as $S\to\infty$ followed by $a\downarrow0$. Combining with (1) gives the following sufficient conditions. Take $S\to\infty$ first, mesh and terminal width to zero second, then $a\downarrow0$.

1. If $H_1+\log p(a)\to0$ in this order, the mean tends to $s$. An upper limit at most zero gives the mean lower bound alone.
2. Given the mean limit $s$, a lower limit of $H_2-H_1$ at least zero gives $\limsup\mathbb E X(X-1)\le s^2$. Convergence of the difference to zero gives equality.
3. If the mean limit holds and $H_r-H_1\to0$ for every fixed $r\ge2$, the factorial moments tend to $s^r$. Finite inclusion-exclusion bounds and then increasing the truncation give $\Pr(X=0)\to e^{-s}$. This last route asks for more than two moments.

For example, in item 2 apply (1) first with each fixed $a$ and use $e^{-2H_2}\le e^{-2H_1+2\eta}$ whenever $H_2-H_1\ge-\eta$. The early ratio $M_2(a)/M_1(a)^2$ tends to one. Take the limits in the specified order. Exact agreement of the first two moments alone does not prove an exponential waiting law.

The dependence target can be written as a covariance. At one interval, first choose a row uniformly over all scale-row pairs. Let $D$ count the other survivors on its scale and $J$ indicate a flag at a random position of that row. When $\mathbb E D>0$ in this experiment,

$$
 q_{2,i}-q_{1,i}=k\frac{\operatorname{Cov}(D,J)}{\mathbb E D}.
$$

Indeed, choosing an ordered pair weights this row by $D$. This identifies the direction of the missing bound. A failure rate systematically **lower** in the presence of other survivors preserves pairs disproportionately. We need control of the integrated bias. No pointwise independence assumption is required.

## 5. Numerical illustration

The [replay](../genuine/hazards.py) uses the new 2,048 searches from exponent 0.475 to 0.500. This diagnostic was developed after the search. Unlike the proposed nonterminal test it includes the last interval. At 250 steps the measured sums were $H_1=0.9457383$ and $H_2=0.9482577$. Inserting them into the exponential approximation gave 4,717.42 hits and 10,938.01 pairs, with respective deterministic error allowances 14.69 and 132.60 rounded upward. The actual totals were 4,715 and 10,922. See the [mesh comparison](../genuine/hazards.txt).

The data for these rates contain the observed failures themselves. This checks propagation. Predictive accuracy would require a source of rates independent of these failures. It leaves both targets of §4 open on arbitrarily large prime shells.

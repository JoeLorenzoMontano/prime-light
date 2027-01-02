# Separating marginal rates from alignment in the empty probability

**Exact finite comparison and analytic draft.** A forecast can miss because the individual rates are off, because successes at different positions in one row line up differently, or because complete rows share a scale more or less often than predicted. We can measure those three contributions separately at every round, with signs. The identity works on any mesh. On fine meshes the coverage question reduces to a mean condition and one signed dependence sum without prescribing a curve for the intermediate rates.

## 1. Exact decomposition on any mesh

Use the [ordered experiment](fine.md#1-statement), or any finite collection of lists on equally weighted scales. Let $N_i$ be the number of actual rows entering interval $i$, $m_i=\mathbb E N_i$, for $0\le i<n$. At a current row $x$ let $X_{xj}$ indicate failure at position $1\le j\le r$ in that interval. Put
$$
 Y_x=\prod_j(1-X_{xj}),\qquad D_x=1-Y_x,\qquad N_{i+1}=\sum_x Y_x .
$$
Use the actual lists for every observation. Write $E_i$ for expectation after choosing a uniform scale-row pair among all current rows, so the scale is weighted by $N_i$ and $x$ is a uniform row on it. Write $\operatorname{Cov}_i$ for covariance under this sampling rule.

Let $a_{ij}$ be arbitrary proposed failure probabilities common across scales. Set
$$
 b_{ij}=E_i X_{xj},\qquad p_i=\prod_j(1-a_{ij}),\qquad p_i^*=\prod_j(1-b_{ij}).
$$
Use zero for $b_{ij}$ and all row expectations when $m_i=0$. Fix $0\le u_n\le1$ and set $u_i=u_{i+1}p_i$ backwards. Write $G_i(v)=\mathbb E (1-v)^{N_i}$ with $0^0=1$. At interval $i$ abbreviate $u=u_{i+1}$. We use the following two weights in $[0,1]$.
$$
 \begin{aligned}
 H_{xj}&=\int_0^1\prod_{\ell\ne j}
 [1-(1-t)b_{i\ell}-tX_{x\ell}]\,dt,\\
 W_x&=\int_0^1 \prod_{y\ne x}
 [1-u((1-t)p_i+tY_y)]\,dt .
 \end{aligned}
$$
$H_{xj}$ looks at the other positions in the same row, $W_x$ at the other rows on the same scale. Empty products are one. Then
$$
 \boxed{\begin{aligned}
 G_n(u_n)-G_0(u_0)
  &=\sum_{i<n} u_{i+1}m_i \bigg[
 (p_i-p_i^*) E_i W_x\\
 &\qquad + E_i W_x \sum_j \operatorname{Cov}_i(X_{xj},H_{xj})
 +\operatorname{Cov}_i(D_x,W_x)\bigg].
 \end{aligned}} \tag{1}
$$

The first term measures the transfer of the proposed column rates to the evaluation sample. The second measures the discrepancy between their empirical product and actual same-row success. The third measures the effect on coverage of failures being associated with what happens to other rows. The attribution uses this particular interpolation. A positive contribution increases the discrepancy in the empty direction at $u_n=1$.

**Proof.** At fixed scale take the product defining $W_x$ over *all* rows. Integrate its derivative from zero to one and average over scales. Its difference is $G_{i+1}(u)-G_i(up_i)=u m_i E_i[(p_i-Y_x)W_x]$. Separate the mean and covariance. Within a row the same derivative calculation with the product defining $H_{xj}$ over all positions gives $p_i^*-E_iY_x=\sum_j\operatorname{Cov}_i(X_{xj},H_{xj})$. Substitute and telescope. No independence or distributional input is used.

For $u_n=1$ the left side is also **forecast coverage minus actual coverage**. One can compute the bracket without either integral over columns. The second term uses just $p_i^*-m_{i+1}/m_i$ times $E_iW_x$. For $W_x$ the product depends only on $N_i$, $N_{i+1}$ and $Y_x$. The first two terms therefore require the current and next counts per scale and the pooled column totals. The third is the residual or can be evaluated directly. None of these error terms is known in advance.

## 2. A simpler signed test on fine meshes

Now use the empirical column rates as the proposed rates, so $a_{ij}=b_{ij}$ and $p_i=p_i^*$. The first term of (1) vanishes. Put $F_i=\mathbb E B_i$, where $B_i=\sum_{x,j} X_{xj}$ counts all flags on a scale, and put $Q_i=\mathbb E\binom{B_i}2$. Write $\lambda_i=F_i/m_i$ with zero at zero mass, and $Z_x=(1-u_{i+1})^{N_i-1}$. Define
$$
 T_i=u_{i+1}m_i\sum_j\operatorname{Cov}_i(X_{xj},Z_x).
$$
If $r$ is fixed, $T_i$ requires just one uniformly sampled position per probe and the number of other survivors *before* this interval. A flag is weighted more when fewer other rows compete. The following approximation is uniform in the terminal $u_n$.
$$
 |G_{i+1}(u_{i+1})-G_i(u_i)-T_i|
 \le 2Q_i+\tfrac12\lambda_i^2\,\mathbb E N_i^2. \tag{2}
$$

Indeed, with $u=u_{i+1}$ and $z=1-u$, removing $d$ rows changes $z^{N_i}$ by $ud z^{N_i-1}$ up to $u^2\binom d2$, by Taylor expansion of $(z+u)^d$ multiplied by $z^{N_i-d}$. Replacing $d$ by $B_i$ in the linear term costs at most $\binom{B_i}2$. Changing $u$ to $up_i$ instead gives a linear term $u(1-p_i)N_i z^{N_i-1}$ up to $u^2(1-p_i)^2\binom{N_i}2$. Since $0\le\lambda_i-(1-p_i)\le\lambda_i^2/2$ by two terms of inclusion-exclusion, the difference of the two linear terms in expectation is $T_i$ within the stated allowance. Use zero for contributions from empty lists.

For any $\tau>0$ a finite total error bound is
$$
 \left|G_n(u_n)-G_0(u_0)-\sum_i T_i\right|
 \le 2\sum_i Q_i + \frac{r\,\mathbb E N_0^2}{\tau}\max_i F_i +(r+1)\tau . \tag{3}
$$
On stages starting at $m_i\ge\tau$ use $F_i\le r(m_i-m_{i+1})$. Over those stages $\sum F_i/m_i^2\le 2r/\tau$ by telescoping $1/m_{i+1}-1/m_i$, charging the last stage separately. Thus $\sum\lambda_i^2\le 2r\max_i F_i/\tau$ there. After the first $m_i<\tau$ the generating functions are all in $[1-\tau,1]$ and $\sum |T_i|\le\sum F_i\le r\tau$ on that tail. No lower bound on the number of survivors is required.

## 3. What remains for the ten-prime law

Use the [prime-step experiment](flow.md#1-marginal-count-reconstruction) with all positions unresolved, $r=k=10$, fixed $s>0$, starting at fixed $a>0$ and stopping at $1/2-\epsilon$. Take $S\to\infty$ on each fixed mesh, then maximum interval width $\delta$ and $\epsilon$ to zero, then $a\downarrow0$. The estimates below rely on the linked analytic drafts.

The [one- and two-mark estimates](flow.md#2-two-marks-from-any-fixed-positive-starting-exponent) give $\max F_i=O_a(\delta)$, $\sum Q_i=O_a(\delta)$ and $\mathbb E N_0^2=O_a(1)$ in the first limit, with dependence on $s,k$ suppressed. The omitted terminal interval costs $O_a(\epsilon)$ in expected rows. Taking $\tau=\sqrt\delta$ in (3) makes the error vanish. Let $X$ be the genuine complete count and $P=\prod_i p_i$. We also have
$$
 \mathbb E X=m_0 P+o(1). \tag{4}
$$
Indeed $|m_{i+1}-p_i m_i|\le Q_i+m_i\lambda_i^2/2$ by the same two inclusion-exclusion bounds. Iterate by contraction on the stages with $m_i\ge\tau$ and use the sum-of-squares estimate in §2. The remaining actual and multiplicatively propagated counts starting at the first $m_i<\tau$ are both below $\tau$ in expectation. This proves (4) including the omitted interval.

By the [early mean estimate](early.md#1-two-results) and [early concentration](flow.md#4-consequences-and-open-inputs), $m_0\to\infty$ and $N_0/m_0\to1$ in probability in the stated limits. Consequently $G_0(v)=e^{-v m_0}+o(1)$ uniformly for $0\le v\le1$. For $N_0\ge m_0/2$ the difference between $(1-v)^{N_0}$ and $e^{-v N_0}$ is $O(1/m_0)$ uniformly, by the logarithm expansion for $v\le1/2$ and exponential decay otherwise. On $|N_0/m_0-1|\le\eta<1/2$, replacing $N_0$ by $m_0$ in the exponential costs $O(\eta)$ uniformly. The complement has vanishing probability.

Combining these facts gives, uniformly over $0\le u_n\le1$,
$$
 \boxed{\mathbb E(1-u_n)^X-e^{-u_n\mathbb E X}
   =\sum_{i<n}T_i+o(1).} \tag{5}
$$
Here $o(1)$ means vanishing limit superior of the absolute error in the stated order. In particular the difference between the genuine empty probability and $e^{-s}$ is
$$
 (e^{-m_0 P}-e^{-s})+\sum_i T_i+o(1),\qquad u_n=1.
$$

Thus if the mean prediction $m_0 P\to s$ is established, **one signed covariance sum vanishing is necessary and sufficient for the empty probability at this radius**. The two inputs use no prescribed shape for the intervening rate curve. The mean condition alone does not imply the first-radius law. Without it the two errors may cancel, so neither input is asserted necessary on its own. A limit superior of the sum at most zero together with a limit inferior of $m_0 P$ at least $s$ suffices for the corresponding lower bound on coverage.

As an illustration of the direction of dependence, if the expected number of flags on a sampled row conditional on its scale's count is nondecreasing in that count, then $T_i\le0$. Indeed $Z_x$ is nonincreasing in the count. Apply the covariance identity with two independent draws and take half the expected product of the two differences. Such monotonicity has **not** been shown for the prime rows. The sign of the aggregate in (5) is the weaker target. This reformulation explains how a systematic error in predicting the mean and a systematic error from alignment across rows can be measured separately.

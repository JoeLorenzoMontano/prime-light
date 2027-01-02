# A signed test for the genuine first-radius law

This is an exact reduction with a vanishing remainder. The prime estimates that would finish it are **open**. The point is to replace the earlier sufficient hypothesis on prime tuples of every order by a specific average with one marked reading at a time. An average can have cancellation even when separate absolute estimates are unavailable. The average still depends on other primes.

## 1. Normalized candidates at the genuine radius

Use the notation of joint.md and any fixed finite collection of distinct depths. Put $L=2\log S$ and take
$$
 R_q=t_q L^{k_q/2},\quad
 \lambda_q=2 C_{k_q} t_q^2,\quad
 \lambda=\sum_q\lambda_q,
 \qquad t_q>0.
$$
A vertex $v=(q,Z)$ is a start in its box. Write $I_v$ for genuine success, $X=\sum_v I_v$. The predicted empty probability is $e^{-\lambda}$. For one depth this is the survival function of the first radius. The replacement of $L$ by $\log h$ in continuous limiting predictions follows by monotonicity, since the ratio tends uniformly to one.

Fix $y=\exp(\log S/\log\log S)$ and put $p=L_y/L$. This $p$ is a normalization and tends to zero. Write $J_v$ for the indicator that **all** readings at $v$ are free of factors through $y$, pairwise different within that vertex and different from $h$. Then
$$
 A=\sum_v p^{k_q}J_v\longrightarrow\lambda
 \quad\text{in mean square}. \tag{1}
$$
Indeed for one depth the box is now larger than the natural box of joint.md by a factor $p^{-k_q/2}$. The separated-tuple argument there applies unchanged to these growing polylogarithmic boxes. In its first and second factorial moments the independent main terms become $\lambda_q p^{-k_q}(1+o(1))$ and $\lambda_q^2p^{-2k_q}(1+o(1))$. The transfer error stays negligible since $y$ beats any power of $L$. For two overlapping distinct vertices the bound before scaling is $O(L^{k_q}/L_y^{k_q+4})$, or zero for depth zero. Multiplication by $p^{2k_q}$ makes this vanish. The scaled diagonal is $O(p^{k_q})$. Thus every component converges in mean square, which suffices for their sum. No prime-tuple assumption was used.

## 2. Remove starts that share a center

Let $\mathcal N(v)$ contain $v$ and every vertex sharing a center $(m/r)Z$ with it, including other depths. These neighborhoods are symmetric and have bounded size because a fixed center equality forces one of finitely many ratios. Define
$$
 X_v^\circ=\sum_{w\notin\mathcal N(v)}I_w.
$$
The mixed prime upper bound in joint.md §5 gives $\mathbb E X=O(1)$ and
$$
 \mathbb E\sum_v I_v\sum_{w\in\mathcal N(v)\setminus\{v\}}I_w=O(L^{-4}).
$$
For any $|G|\le1$ on the nonnegative integers it follows that
$$
 \mathbb E\sum_v I_vG(X_v^\circ)=\mathbb E[XG(X-1)]+o(1),\qquad
 \mathbb E\sum_v p^{k_q}J_v G(X_v^\circ)=\lambda\mathbb E G(X)+o(1). \tag{2}
$$
Interpret the first product as zero at $X=0$. For the second equality the total cost of replacing $X_v^\circ$ by $X$ is at most $2\max_q p^{k_q}$ times the maximum neighborhood size times $\mathbb E X$, hence vanishes. Now apply (1). These remainders are uniform over such $G$. No independence from the remaining vertices is asserted.

## 3. An exact test with the prime indicator on a single new position

Order the positions at each vertex, for example the initial two, then each new row from left to right. Let $P_{v,i}$ indicate primality of the $i$th label. Write
$$
 D_i(G)=\mathbb E\sum_{v:\, k_q\ge i}
 p^{k_q-i} J_v\left(\prod_{j<i}P_{v,j}\right)
 (P_{v,i}-p) G(X_v^\circ).
$$
All norms exceed $h$ for large $S$, and then $J_v\prod_i P_{v,i}=I_v$ exactly. Telescoping and (2) give
$$
 \sum_i D_i(G)=\mathbb E\big[XG(X-1)-\lambda G(X)\big]+o(1). \tag{3}
$$
With $G=1$ the equality before the $o(1)$ simply subtracts $\mathbb E A$. Hence for the ten-reading case **a total deficit strictly smaller than $\lambda$** in the limit, meaning $\liminf\sum_i D_i(1)>-\lambda$, would suffice for positive coverage by the bounded second moment. This is equivalent to the positive-mean goal. It does not yet imply the curve.

There is a more precise test directly for the first radius. Use the bounded nonnegative function
$$
 G_\lambda(n)=\int_0^1 u^n e^{-\lambda u}\,du.
$$
Integrating the derivative of $u^n e^{-\lambda u}$ gives $nG_\lambda(n-1)-\lambda G_\lambda(n)=e^{-\lambda}-\mathbf1_{n=0}$ including $n=0$. Consequently
$$
 \Pr(X=0)=e^{-\lambda}-\sum_i D_i(G_\lambda)+o(1). \tag{4}
$$
In particular at depth two alone, cancellation in **one sum of ten signed averages** for each fixed $t>0$ is necessary and sufficient for the proposed ten-prime first-radius law. The analogous mixed test gives the joint empty probability across depths. One need not prove every factorial moment asymptotic to establish these void probabilities. Formula (4) is an application of the elementary Poisson characterizing identity, with a specific candidate measure and a proved removal of geometrically overlapping neighbors.

## 4. Size of the intermediate expressions

Every term in (3) is bounded, even without assuming cancellation. Here are the details. Fix $v$ and require the first $i$ positions to be genuine and all $k=k_q$ readings to pass the cutoff. Use the square in RADIUS §4 with $D_0=S^{1/10}$, $\kappa=k+1$, $Y=D_0^{1/(8\kappa)}$ and regular split primes not dividing the cleared discriminant. Eventually $y<Y$. At each such prime through $y$ forbid all centers and zero, so the forbidden fraction is $1-(1-(k+1)/p')^2$ at prime $p'$. At larger sieving primes through $Y$ forbid only zero and the $i$ selected centers, giving $1-(1-(i+1)/p')^2$. The lattice boundary estimate is unchanged. The expectation of the log of the selected squarefree divisor under the denominator product is bounded by the all-centers version, so at least half the mass lies below $D_0$. By the split-prime Mertens estimate the denominator is
$$
 \gg (\log y)^{k-i}(\log S)^{i+1}/W(\Delta).
$$
In detail the two products contribute powers $k+1$ through $y$ and $i+1$ between $y$ and $Y$. Omitting primes dividing the discriminant costs at most $W(\Delta)$ with a sufficiently large fixed coefficient. Dividing the lattice bound by the number of actual step primes costs one power of $\log S$. Summing over $Z$ by the packing argument gives
$$
 \mathbb E\sum_{v\text{ at }q} J_v\prod_{j\le i}P_{v,j}
 \ll \frac{L^k}{L_y^{k-i}L^i}=p^{-(k-i)}.
$$
Use the symmetrized representatives for this bound, or bound each prescribed orientation by four times its symmetrized count. Thus after the indicated scaling every prefix mass is $O(1)$, and so is each signed average.

## 5. What this does and does not settle

The earlier typical-tuple assumption in RADIUS §6 is a sufficient input for all moments. Here the unknown is an average with a bounded weight that depends on the competing, geometrically disjoint starts. Equations (1) and (2) remove two potential sources of error rigorously. They do not show cancellation in (3) or (4). The last step could depend on all previous successes, and a proof of the mean alone would still leave the dependence on $X_v^\circ$ open. One should not substitute independence for this missing estimate.

A concrete first target is the first two positions together, with $G=1$ and the other eight positions only sifted. Its normalized mass is
$$
 p^8\,\mathbb E\sum_{Z\in B_{tL^5}} J_{(2,Z)}P_{(2,Z),1}P_{(2,Z),2}.
$$
The preceding argument gives a constant upper bound. A positive lower bound would prove genuine simultaneous primality for the central pair with the other eight labels screened at the ten-reading radius. The power-radius pair argument in duo.md does not reach that radius. Subsequent rows would require separate estimates.

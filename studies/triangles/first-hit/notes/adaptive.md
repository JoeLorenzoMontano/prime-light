# A sharper distribution bound for the 23-factor test

**Draft for review.** This extends [the void estimate](void.md), using its arithmetic inputs. It still allows composite readings. The main change is to count a product of ten divisors only as heavily as the evidence that additional factors can occur with it.

Write $y=S^{1/N}$ and retain the definitions of $L_y,C,t,\mu=2Ct^2,Y,V_S$ from the void estimate. The start radius is $tL_y^5$. With **$N=520$** the proposed bound is
$$
 \limsup_{S\to\infty}\sup_{t\ge0}|V_S(t)-e^{-\mu}|\le0.0002.
$$
For $0\le\mu\le1$ the signed error lies between $-2\cdot10^{-12}-o(1)$ and $0.000015+o(1)$. Changing $N$ changes both the factor cutoff and the radius normalization. We also obtain a better bound on the cost of discarding starts for the original **$N=360$** test.

## 1. Witnesses for excessive factor counts

Let $X$ count starts passing the roughness test before the extra deletions, as in the void estimate. Work at fixed $t>0$. Repeated factors and reading equalities cost $o(1)$ by [BOUNDED_FACTORS §4](../prior/BOUNDED_FACTORS.md). In a remaining reading with at least 24 prime factors, choose 24 corresponding distinct split prime ideals. For each give its norm $q>y$ integer cost
$$
 i=\lfloor g\log q/\log y\rfloor, \qquad g=3 .
$$
Thus $i\ge g$. Their total cost is eventually at most $2Ng$, since the reading is $O_t(S^2)$ and the total is integral. Put
$$
 M=(N-37)g-24,\qquad D=2Ng-M .
$$
We use ordered lists of distinct ideal divisors, starting with cost budget $M$. If budget $j$ remains, the unselected members of the chosen 24 have cost at most $D+j$, provided we have selected only from those 24.

**First ten.** Give every ordered choice of ten distinct split prime ideal divisors above $y$, of total cost $s<M$, the weight
$$
 \frac{24(M-s)}{(24)_{10}(14M-10D)}.
$$
Among the chosen 24, summing these weights gives at least one. Indeed the mean of $s$ over all ordered choices from them is at most $10(M+D)/24$, and the positive part can only increase the sum. Both choices of $N$ have $14M>10D$.

**Additional tests.** At a prefix with $r$ remaining slots from the 24 and budget $j$, either stop with multiplier one, or extend by one more distinct split prime ideal divisor of cost $g\le i<j$ with multiplier
$$
 \frac{j-i}{(r-1)j-D}.
$$
Extension is permitted only if $(r-1)j>D$. Among the $r$ remaining members, the sum of the positive numerators is at least $rj-(D+j)$. Thus the sum of child multipliers is at least one on such a prefix. Stop at $r=0$. The decision at each prefix will use only $(r,j)$. By induction, the sum of the products of the weights over all terminal lists is at least one for every excessive reading. In that induction only prefixes drawn entirely from the chosen 24 are needed. The majorant itself ranges over all divisors available to the reading.

## 2. Cost in the residue model

For each fixed cost $i$ the reciprocal mass of the split prime ideals in that bin, with weight $1/(q-1)$, tends to $\log((i+1)/i)$ by the split-prime reciprocal sum. Bound this limit above by
$$
 w_i=\frac{2}{2i+1}\left(1+\frac1{12i(i+1)}\right).
$$
Indeed $\log((i+1)/i)=2\operatorname{arctanh}(1/(2i+1))$. Bound every denominator from the cubic term onward in that series below by three. For nonnegative arrays define
$$
 (T f)(j)=\sum_{i=g}^j w_i f(j-i).
$$
Set $B_0(j)=1$ and for $1\le r\le14$ take
$$
 B_r(j)=\min\left(1,\frac{T[\ell\mapsto\ell B_{r-1}(\ell)]\,(j)}
 {(r-1)j-D}\right),
$$
using one when the denominator is nonpositive. The minimum selects whether to stop or extend. Dropping the distinctness restriction only in the upper bound on the reciprocal sums, this recurrence bounds the continuation cost in the residue model. The endpoint $i=j$ contributes zero. Consequently the total reciprocal cost for one reading is at most
$$
 A=\frac{24}{(24)_{10}(14M-10D)}
       T^{10}[\ell\mapsto\ell B_{14}(\ell)]\,(M)+o(1).
$$
The computation rounds $w_i$, each convolution and each division up to multiples of $10^{-18}$. Choose the stop or extend decision by comparing the rounded continuation cost with one, stopping on ties. The resulting rounded values $\widehat B_r$ bound the cost of this explicit strategy by induction. Denote the corresponding upward-rounded convolution result by $\widehat A$. It is this value that certifies the bound for the chosen strategy.

Each terminal list has at most 24 members. Its ideal product has norm at most $y^{(M+24)/g}=y^{N-37}$. Multiply the divisibility indicator for the list by the hard upper square from [the void estimate §3](void.md) with $m=10,u=17,\theta=1$, of mean at most $(1.023+o(1))W$. The support after multiplication has norm at most a fixed constant times $y^{N-3}$, and $N-3<0.995N$ in both cases. The small and additional ideals separate uniquely at $y$. A prescribed product of additional ideals comes from at most $24!$ orderings, with all weights bounded independently of $S$, since all cost parameters are fixed. Each product specifies at most one allowed unit class for the step. Thus the transfer argument of the void estimate applies to the whole weighted sum. Summing over all ten readings and all starts yields
$$
 \mathbb E(X-Y)\le 10\cdot1.023 \widehat A\mu+o(1)
 \le\begin{cases}
  0.0000104\mu+o(1)&N=360,\\
  0.0000144\mu+o(1)&N=520 .
 \end{cases}
$$
For $N=360$, [substitution](../checks/check_void.py) in [the original polynomial bound](void.md) already reduces its upper error through $\mu=1$ to less than $0.000011+o(1)$, keeping the original lower bound.

## 3. Higher moments for the second cutoff

Use $N=520$ for the rest. The smooth square from [the void estimate §2](void.md) with $u=258$ and tail threshold 256 fits, since $2u+1=517<0.995N$. For orders 1 through 17 take $\theta=0.77$, then 0.67 and 0.57 for orders 18 and 19. At order 20 use only the hard upper square at $u=258$, $\theta=0.48$. The resulting relative factorial moment error bounds, up to additive $o(1)$ per moment, are
$$
 \eta_1=\cdots=\eta_{17}=10^{-12},\qquad
 \eta_{18}=2\cdot10^{-10},\quad
 \eta_{19}=3\cdot10^{-7},\quad
 \eta_{20}=4\cdot10^{-7}\quad\text{(upper only at 20).}
$$
Apply [the integer-polynomial argument of §4](void.md) with ten adjacent pairs of roots for the upper bound and nine for the lower. The leading coefficient of the upper polynomial is positive. The lower polynomial has degree 19. The [rational check](../checks/check_adaptive.py) records all choices, bounds the error on cells of width 0.01, and adds $0.0000144\mu$ only on the upper side. The exponential Taylor remainder used there is bounded by twice its first omitted term for $0\le\mu\le11$, since each subsequent ratio is at most $11/44$.

The [computed bounds](../checks/check_adaptive.txt) are below 0.00018 on the upper side through $\mu=11$ and below 0.00006 on the lower side through $\mu=9$. Beyond those ranges use monotonicity of the empty probability at 11 and the trivial lower bound zero at 9, respectively. Compact uniformity follows by the same monotone sandwich as in the void estimate. This proves the claimed estimate subject to the arithmetic inputs in that note. The computation verifies the numerical inequalities only.

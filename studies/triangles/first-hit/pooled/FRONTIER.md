# When can two or three positions force a majority?

**A sharp result for a comparison model.** The threshold for forcing a positive mean on one row differs from that for forcing a majority of scales. We give an exact answer for majority with two or three flag positions **in total**. Flags can come from different rows. A common unobserved variable can coordinate the failures of an entire scale. No calculation here gives the frequencies on actual prime steps.

## 1. The information allowed

Fix a cutoff $1/3\le\beta<1/2$. In the [prime and semiprime benchmark](../notes/parity.md#2-a-reference-model-and-its-limits), put
$$
 q=\log((1-\beta)/\beta),\qquad u=q/(1+q),\qquad
 \lambda=s(1+q)^{10}.
$$
At each scale draw a Poisson count $A$ of mean $\lambda$. Give each of the ten slots in each row a flag, independently with probability $u$. Let $d_i$ be the number flagged in row $i$. A scale is empty if no row has $d_i=0$. This includes $A=0$.

Consider all alternative laws with the same count distribution and, given each count, the same joint law for **any** set of at most $b$ distinct slots. They may have arbitrary dependence at higher orders. For $b=2,3$, ask whether some sufficiently large **fixed** $s$ forces coverage strictly above half under every such law. Equivalently, can any argument using just these joint frequencies guarantee a majority? This excludes selecting slots on the basis of other observed flags. The positive implications below only require a few *unconditional* moment sums. The negative examples match even the stronger count-conditioned information.

| Total slots $b$ | Majority can be forced exactly when | Threshold in $\beta$ |
|---|---|---|
| 2 | $u<1/10$ | $\beta>1/(1+e^{1/9})\approx0.472250765$ |
| 3 | $u<u_*$ | $\beta>1/(1+\exp(u_*/(1-u_*)))\approx0.470684371$ |

Here $u_*=0.105063058182\ldots$ solves $2-30u+180u^2-720u^3=0$. The derivative is strictly negative. [Rational checks](frontier.py) · [Bounds](frontier.txt).

## 2. Two slots

Write $U=\sum_i(1-d_i)$. Its mean and variance match the reference because $U^2$ uses at most two slots per term. The mean is $\lambda(1-10u)$ and the variance is $\lambda\mathbb E(1-d)^2$ for $d\sim\mathrm{Binomial}(10,u)$, by expanding the Poisson sum. On an empty scale $U\le0$. Thus for $u<1/10$ the empty probability tends to zero as $\lambda\to\infty$, uniformly over the alternative laws.

At $u=1/10$, choose a fair coin once per scale, independently of $A$. On one side set every $d_i=1$. On the other side draw independently from counts $0,1,3$ with probabilities $0.6,0.1,0.3$. Place each row's flags uniformly and independently given the counts. Both sides have mean one per row. The mixture has $\mathbb E\binom d2=0.45$, matching the binomial. Thus two slots within one row or across two rows have the correct joint law. One side is always empty. To reach any larger $u$, independently flag each previously clear slot with probability $(u-0.1)/0.9$. This preserves agreement through order two and cannot rescue an empty scale.

## 3. A cubic inequality valid on actual lists

For arbitrary rows set
$$
 Y=\sum_i(2-d_i),\quad T=\sum_i r(d_i),\quad
 r(d)=d(d-2)(d-3)/2=d-2\binom d2+3\binom d3.
$$
The integer values of $r$ are nonnegative. For $d\ge1$, $r(d)-(2-d)=(d-1)(d-2)^2/2\ge0$. Therefore on an empty scale $T\ge Y$. Writing $p$ for the empty probability, $m=\mathbb E Y$ and $\sigma=\mathrm{sd}(Y)$, Cauchy–Schwarz on the covariance gives
$$
 \mathbb E T\ge p m-\sigma\sqrt{p(1-p)}.
$$
Hence $m-\sigma>2\mathbb E T$ suffices for a majority. A related pointwise bound, for any $c$ and $z\ge0$, is
$$
 z(2c-z)\mathbf1_{\rm empty}\le 2zT+(Y-c)^2.
$$
On an empty scale the slack is $2z(T-Y)+(Y-c+z)^2$. [CubicGate.lean](../../lean/CubicGate.lean) checks the rational version and sums it over lists. [Lean output](gate.txt). Setting $c=m+\sigma$, $z=2\sigma$ recovers the majority test for $\sigma>0$ when $m>0$.

In the benchmark $m=\lambda(2-10u)$, $\sigma^2=\lambda\mathbb E(2-d)^2$, and $\mathbb E T=\lambda(10u-90u^2+360u^3)$. These quantities only need the first three single-row flag moments and the two-row product of linear scores. Subtraction gives the cubic in §1. Strict positivity makes the test succeed for sufficiently large fixed $s$.

## 4. Sharp upper envelope for the empty fraction

Here is a matching construction and a stronger statement. Let $p_{\max}(u,\lambda)$ be the supremum of the empty probability given the three-slot information. For $u<1/10$ its limit as $\lambda\to\infty$ is zero by §2. For $u\ge u_c$ it is one, where $u_c\in(0.20,0.21)$ is the root of $1-10u+37.5u^2-60u^3=0$ in that interval. Between them define $k=2$ on $[1/10,1/8]$, $k=3$ on $(1/8,u_c]$, and $\mu=10u$. Use masses on $0,1,k,k+1$ given by
$$
 h_{k+1}=\frac{90u^2(8u-k+2)}{k(k+1)},\qquad
 h_k=\frac{90u^2(k-1-8u)}{k(k-1)},\qquad
 h_1=\mu-kh_k-(k+1)h_{k+1},\quad h_0=1-h_1-h_k-h_{k+1}.
$$
These match the first three factorial moments of a binomial row by substitution. The last two positive-index masses $h_k,h_{k+1}$ are nonnegative from the intervals. The mass $h_1$ equals $10u(1-9u+36u^2)$ or $10u(1-6u+12u^2)$, both positive. The mass $h_0$ equals $1-10u+45u^2-120u^3$ or the polynomial defining $u_c$. Both decrease on their respective intervals and agree at $1/8$, so $h_0\ge0$.

Then
$$
 \boxed{\lim_{\lambda\to\infty}p_{\max}(u,\lambda)=
 \min\{P,Q\},\qquad
 P=\frac{(k-1)h_1}{k-\mu},\quad Q=\frac{k h_1+h_k}{k+1-\mu}.}
$$

**Upper bound.** The polynomials $F(d)=d(d-k)(d-k-1)$ and $G(d)=d(d-k-1)^2$ are nonnegative at the permitted counts. For $d\ge1$, they majorize $k(k-d)$ and $k(k+1-d)$ respectively. The differences are $(d-1)(d-k)^2$ and $(d-1)(d-k)(d-k-1)$. Apply the covariance argument of §3 to each after dividing by $k$. The two linear sums have means $\lambda(k-\mu)$ and $\lambda(k+1-\mu)$ with standard deviations $O(\sqrt\lambda)$. Evaluating the cubic means on $h$ gives $p\le\min(P,Q)+O(\lambda^{-1/2})$.

**Attainment.** Put $p=\min(P,Q)$. Split $h$ into a bad submeasure of mass $p$ and a good one of mass $1-p$, each with mean $\mu$ after normalization.

* If $P\le Q$, put $h_1$ at 1 and $P-h_1$ at $k$ in the bad part. This is feasible since $\mu\ge1$ and $P-h_1\le h_k$ is exactly $P\le Q$.
* If $Q<P$, put $h_0$ at 0 and $1-Q-h_0$ at $k+1$ in the good part. Indeed $1-Q=(k+1)h_0/(k+1-\mu)$ and $Q\ge h_1+h_k$ is equivalent to $Q\le P$.

Assign the remainder to the other part. Choose one type for the whole scale independently of $A$, then draw rows independently from that normalized part and place flags uniformly within each row. Omit any type of mass zero. A single row matches all the required moments. For a test spanning multiple rows, at least one row has a single tested slot, with the same probability $u$ under either type. Factor it out and repeat, or use the single-row match for the remaining pair. All joint laws through order three follow by inclusion-exclusion. Bad scales are always empty. On good scales the probability of no clear row tends to zero since the conditional mass at zero is positive. At $u_c$ the unsplit law has $h_0=0$ and works at every $\lambda$. Add independent flags as in §2 for larger $u$.

**Why the majority threshold is exact.** The switch $P\le Q$ is equivalent to $(\mu-1)h_1-(k-\mu)h_k\le0$. Its left side is $10u(1-u)(9u-1)$ or $10u(1-u)(6u-1)$ for $k=2,3$. In particular at $u_*$ the minimum is $P=h_1/(2-10u_*)=1/2$. This construction keeps at least half the scales empty for *every* intensity. Adding independent flags carries the obstruction to all larger $u$. The endpoint $u_c$ corresponds to $\beta\approx0.434276143$, recovering the separate [positive-mean threshold](../notes/frontier.md). The interval between the two thresholds measures the difference between forcing some hits and forcing a majority.

These adversarial laws on flags need not come from norms. They bound what is logically implied by a restricted set of data. A proof using arithmetic identities, a different screen, or additional joint information is outside this obstruction.

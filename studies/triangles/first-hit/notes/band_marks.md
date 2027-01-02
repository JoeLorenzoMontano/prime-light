# Matching the prime scale of rarity with a divisor interval

**Analytic draft for review.** On the original prime steps and original grid we give a test that produces the proposed first-radius law by requiring a prime divisor in a short interval at each of the ten positions. **Every marked reading is composite.** This is a calibrated comparison for simultaneous alignment. It does not prove the law for primes. We also put back one genuine prime reading and control every proper intersection involving it, relative to that column's own size. At a full tenfold intersection the proof stops.

## 1. A rare outcome for each screened position

Use the [ten readings](../README.md#definition-and-conjecture), $L=\log S^2$, $R=\lfloor t L^5\rfloor$ with fixed $t>0$ and $s=2C_{10}t^2$. Use the [screen normalizations](cycles.md#1-statement-for-genuine-prime-steps) $d_x,L_x,V(x)$ and $n_R=R(2R+1)$. Choose fixed $0<\epsilon<1$ and set

$$
 x=\exp(L^{1-\epsilon}),\qquad \theta=L_x/L,\qquad \mu=n_R V(x).
$$

Let $y$ be the first rational prime above $x$ for which $p=1-d_y/d_x\ge\theta$. Here $p$ denotes a probability. Since $L_w\sim e^{\gamma_E}\log w$ by [the local product calculation](divisors.md), eventually $y\le x^2$. Each individual prime changes the ratio by $O(1/x)$ at most, so

$$
 p=\theta+O(1/x)\asymp L^{-\epsilon},\qquad \mu p^{10}\longrightarrow s.
$$

Retain every geometrically eligible row in which all ten readings avoid prime divisors through $x$. Mark a position if it has a prime divisor in $(x,y]$. All readings have order $S^2$, so such a divisor is always proper for large $S$. For $B\subseteq K=\{1,\dots,10\}$ let $A_B$ count retained rows marked everywhere in $B$. Positions outside $B$ may have either outcome. Write $A=A_\varnothing$. The probability space uses a uniform eligible prime scale in $(S^2,4S^2]$ and its positive representative.

**All ten marks.** The counts $A_K$ in any finite set of disjoint scaled radial intervals $(t_1,t_2]$ converge jointly to independent Poisson variables of means $2C_{10}(t_2^2-t_1^2)$. In particular the probability of no such row through $R$ tends to $e^{-s}$. For every proper $B$,

$$
 \frac{A_B}{\mu p^{|B|}}\to1\quad\text{in mean square}. \tag{1}
$$

**One genuine reading.** Fix a position $i$ and let $G_B$ count rows in $A_B$ with reading $i$ prime, where $i\notin B$. Write $G=G_\varnothing=C_{i,x}$ in the notation of the column comparison. For every $|B|\le8$,

$$
 \mathbb E_h\frac{|G_B-p^{|B|}G|}{\mu p^{|B|+1}}=o(1). \tag{2}
$$

Thus a genuine prime and up to eight specified marks align, in the stated absolute error, as if the marks had been sampled independently of that column. The unknown factor $G/(\mu p)$ is retained. No positive lower bound for it is asserted.

## 2. Why the fully marked law holds

First use all four representatives of each prime step, selected uniformly. This preserves all full-row counts. The mean square bound for a particular $B$ on positive representatives follows by positivity with a factor of four.

Take any fixed tuple of $j$ distinct starts in the box. With [the shared-center notation](../prior/RADIUS.md#2-a-bound-for-multiple-successes), write $M$ for the number of distinct reading centers in all rows and $m$ for the number of distinct centers required to be marked. Let $W_x$ be the independent unit-residue probability of the joint screen through $x$. The probability of the screen and required marks is

$$
 W_x p^m+O_{j,t,D}(L^{-D}) \tag{3}
$$

for every fixed $D>0$, initially omitting norm equalities. Indeed the [prime-step comparison](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples) applies after inclusion-exclusion on the required marks. Each of the resulting bounded number of terms just extends the screen to $y$ at selected centers. Use block order $\lfloor L^\epsilon/100\rfloor$ with ideal support at most $O(y^{4\lfloor L^\epsilon/100\rfloor+4})\le S^{0.2}$ eventually. The factorial tail beats every inverse power of $L$. The weighted distribution estimate and omitted inert tests have the same accuracy. The argument permits differing cutoffs by omitting any inactive labels when listing the forbidden roots at an ideal. Norm equalities cost $O_{j,t}(L/S)$ per tuple by [quadratic slicing](../prior/RADIUS.md#6-what-is-missing-for-primes).

Above $x$ all distinct centers give distinct nonzero roots in every residue field, since the norms of the cleared centers and their nonzero differences are only powers of $L$ in size. Equal centers give identical tests there. Avoiding any $l$ selected centers in the interval thus has factors $1-l/(Q-1)$ over fields of size $Q$. Their product is $(d_y/d_x)^l+O_j(1/x)$ since each factor differs from $(1-1/Q)^l$ by $O_j(Q^{-2})$. Inclusion-exclusion gives (3).

For separated tuples all $10j$ centers are distinct. Use [the averaged residue estimate](clock.md#2-averaging-with-a-power-saving) through $x$, whose proof there uses only the box scale $D_0=L^5$ and uniform field estimates. It gives the product of the shell volumes times $V(x)^j$, with error $O_{j,t}((L^{10}V(x))^jD_0^{-1/3})$ before the extra factor $p^m$. For full marks $m=10j$, so the separated contribution tends to the desired product of Poisson factorial moments. With a fixed proper $B$ required at each row, $m=j|B|$ and the contribution in the whole box is $(1+o(1))(\mu p^{|B|})^j$.

For tuples with $a<j$ connected components, [the overlap estimate](../prior/RADIUS.md#2-a-bound-for-multiple-successes) gives $M\ge10a+2(j-a)+2$. There are at most $O_{j,t}(L^{10a})$ such choices. The residue bound there gives $W_x\le L_x^{-M}L^{o(1)}$ times a fixed constant, since the exceptional product is over divisors of a nonzero integer of size $L^{O_j(1)}$. At full marking $m=M$, so the contribution is $O_{j,t}(L^{-4+o(1)})$. For proper $B$ there are at least $a|B|$ marked centers, taking one representative per component. The contribution is at most $L^{o(1)}(\mu p^{|B|})^a$, negligible compared to order $j$ since $\mu p^{|B|}\asymp L^{\epsilon(10-|B|)}$. In (3) the freely chosen $D$ absorbs every tuple count. This proves the full law by the factorial moment method and (1) by the first two moments.

## 3. Keeping a genuine prime column

Here we prove (2) for positive steps directly, using [the cycle argument](cycles.md#2-two-prime-endpoints). Take $b=|B|>0$ and the same endpoint variables, offset measures and sign weight as in §§2–3 there. Take $u=(\log L)^2$ and endpoint cutoff $Y=\exp(L/u)>y$. Denote by $I_x$ the indicator of integrality, box membership and screening through $x$ at the nine other readings, and by $J_B$ the indicator of marks in the $b$ positions. Put

$$
 D_B=\frac{I_x}{d_x^9}\left(\frac{J_B}{p^b}-1\right).
$$

As before norm equalities cost a negligible amount after every fixed power of $L$. The endpoint weights are $f,g$ from the cycle proof, with arbitrary sign on the prime step. Proving $\mathbb E f g D_B=o(1)$ suffices, since $\mu p\asymp n_R d_x^9/L$. The same operator norm estimate bounds its absolute value by $O_n(u^2)$ times the $n$-th root of the expected trace for the kernel $D_B$ with endpoint measures weighted by $\nu=\mathbf1_{\text{screened through }Y}/d_Y$. The two endpoint masses have bounded second moments by the same two-center argument.

Fix the offsets in the alternating cycle of length $n$. Expand every parenthesis and every required mark by inclusion-exclusion. Use the [unconditioned residue comparison](cycles.md#3-averaging-around-a-cycle) on the lattice corner with cutoff $Y$, block order $\lfloor u/16\rfloor$ and the exact low modulus there. The relative block error $\exp(-c_n u\log u)$ now absorbs **all** normalizations, including $p^{-bn}$, which together are only $L^{O_n(1)}$. Lattice and inert tail errors do as well. Thus one may use the residue model to arbitrary inverse powers of $L$ in absolute error.

In that model first require all vertex and edge screens. When centers are distinct, the normalized probability of these screens is at most $L^{o(1)}$ uniformly. For clarity the finitely many exceptional small primes cost a constant. At other fields the factors after dividing by the individual unit fractions are $1+O_n(Q^{-2})$ unless a cleared difference norm vanishes modulo the prime. Those primes cost a product of $1+O_n(1/\ell)$ over rational primes $\ell$ dividing a nonzero integer bounded by $L^{O_n(1)}$, hence $L^{o(1)}$. Integrality and box indicators depend only on offsets.

Conditional on the screens with positive probability, the fields in $(x,y]$ have just the $n$ vertex exclusions, all distinct. The probability of avoiding $l$ further centers has factors $1-l/(Q-n)$. As in §2 their product is $(1-p)^l+O_n(1/x)$. Thus the probability of marking all $l$ selected centers is $p^l+O_n(1/x)$. For distinct centers the constant terms in the product of the $n$ parentheses cancel. The remaining error $O_n(p^{-bn}/x)$ still beats every inverse power of $L$.

For repeated centers use the full formal configuration of [cycles §4](cycles.md#4-repeated-centers-and-long-cycles). Merge each class of equal centers. Retain the strongest screening cutoff. Each term requiring a marked center already screened through $Y$ vanishes. In the other terms let $l$ be the number of distinct required marks. The same conditional calculation gives $p^l+O_n(1/x)$, using the number of distinct vertices in place of $n$. Hence the loss per class can be bounded by the cost of discarding everything except one representative. Vertex and marked-point weights have exponent at most one in $L$ because $1/d_Y\ll L$ and $1/(d_x p)\ll L$. A point with just the $x$ screen has exponent $1-\epsilon$. Indeed each discarded screen loses its inverse density, and each duplicate required mark loses $p^{-1}$. Keeping the strongest condition saves the most, so an arbitrary choice of representatives suffices for the upper bound on exponents. Positions where the expansion drops a marking condition can only reduce this loss.

One vertex plus the nine points of an incoming edge now has weight at most

$$
 w=1+b+(9-b)(1-\epsilon)=10-(9-b)\epsilon.
$$

Since $b\le8$, we have $w<10$. Choose fixed even $n\ge4$ with $(10-w)n>8(w-1)$. At coincidence rank $r>0$ the probability over offsets is $O_n(L^{-10r})$ and the loss is at most $wr$ powers of $L$ for $n>8r$, at most $wr+w-1$ otherwise, by the path and cut argument there. A fixed power remains after absorbing $L^{o(1)}$ and powers of $u$. This proves (2). At $b=9$ the strict inequality disappears. The argument gives no such prediction for the last intersection.

## 4. Block shuffles and the actual gap

Partition $K$ into at least two nonempty blocks. Independently permute the rows of each entire block, keeping its internal column relationships. For each block $D$ let $c_D$ count its all-success rows, using marks as successes. Given the data, the shuffled count $X'$ satisfies

$$
 \mathbb E[(X')_j\mid\text{data}]=(A)_j\prod_D\frac{(c_D)_j}{(A)_j}
$$

when $A\ge j$, with zero otherwise. By (1), $c_D=A_D\sim\mu p^{|D|}$ in probability, all diverge, and the conditional factorial moments tend to $s^j$ in probability for each fixed $j$. Thus the conditional count tends in total variation in probability to Poisson$(s)$. Indeed every subsequence has a further subsequence with simultaneous moment convergence almost surely, giving weak convergence by moment determinacy and total variation on the nonnegative integers by truncation. Together with §2 this proves agreement of the **unconditional** count laws of original and shuffled marks. It gives no conditional independence assertion about the original labels given all their margins.

Now replace the mark at $i$ with actual primality, keeping the remaining nine marks. The block containing $i$ has $c_D=G_{D\setminus\{i\}}$ and (2) applies since $|D|\le9$. Set $T_i=G/(\mu p)=O_{\Pr}(1)$ by [the single-column bound](cycles.md#6-transferring-fluctuations). For every such partition the probability of shuffled coverage is

$$
 1-\exp(-sT_i)+o_{\Pr}(1).
$$

Indeed the conditional mean is $sT_i+o_{\Pr}(1)$. The error bound in [the shuffle inequality](columns.md#1-an-exact-finite-comparison) applies to any number of blocks. Its terms $\lambda^2/c_D$ vanish in probability even if $T_i$ approaches zero, by cancelling one normalized block factor, as each scale $\mu p^{|D|}$ diverges. All these comparisons hold simultaneously for all partitions, a fixed finite set.

An exact remaining target is to define $X_j$ for $0\le j\le10$ by requiring primality at the first $j$ positions in a fixed order and marks at the rest, always on the screened rows. The only random variable needed is the prime scale. The first-radius law is equivalent to

$$
 \sum_{j=1}^{10}\big(\Pr(X_j>0)-\Pr(X_{j-1}>0)\big)\to0
$$

for every fixed $t>0$, by §2 and telescoping. This allows cancellation. Even the first change requires information beyond (2), since it involves the genuine prime and **all nine** marks on the same row. The interval was specifically chosen to match the predicted order and constant. Agreement of this constructed comparison with the conjectured law gives no evidence on its own for a transfer to genuine primes.

## 5. A signed comparison leaving out the tested label

For a fixed tuple of $j$ distinct rows choose a prime or mark requirement independently **as a specification** at each position, always retaining the $x$ screen. With the notation of §2 and the [exceptional product](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) we have

$$
 \Pr_h(\text{all requirements})\ll_j L^{-M} W(\Delta). \tag{4}
$$

Merge equal centers. Different requirements there are impossible because a mark forces a divisor of both readings strictly smaller than either norm. Write $g$ for the number of genuine and $m$ for the number of marked centers. For each marked center choose one witnessing prime ideal over a rational prime $\ell$ in $(x,y]$. Each choice fixes a residue class of the step at that ideal. Two distinct centers cannot use the same ideal since all difference norms are smaller than $x$ after clearing denominators. Let $Q$ be the product of the ideal norms. Then $Q\le y^{2m}=S^{o(1)}$. The sum of $1/Q$ over these choices is at most

$$
 \left(\sum_{x<\ell\le y}\sum_{\mathfrak p\mid\ell}1/N\mathfrak p\right)^m
 \le [-\log(1-p)]^m\ll_j p^m.
$$

Use the [tuple upper sieve](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) in unconditioned lattice steps in this class, with the step and $g$ genuine centers tested through $S^{1/10}$ and all other centers through $x$. Omit the rational primes used by the witnesses, a bounded number above $x$. The enlarged residue constraint multiplies the main term by $1/Q$ by the Chinese remainder theorem. To check the error, in a cross term of modulus $d$ in the sieve square, the joint test is periodic in each coordinate modulo $d$ times the product of the distinct witnessing rational primes. Its absolute value is at most one. The incomplete boxes thus cost at most $S^{1+o(1)}d$ per term, hence $O(S^{1.4+o(1)})$ in total for each choice. The number of choices is $S^{o(1)}$.

The sieve denominator is at least a constant times $L^{1+g} L_x^m/W(\Delta)$ by the split-prime product through a sufficiently small fixed power of $S$, as in [cycles §6](cycles.md#6-transferring-fluctuations). Sum over the witnessing ideals and divide by the prime-step density. This proves (4) since $p/L_x\sim1/L$. Summing over pairs with a shared center, using $M\ge14$ and the bounded average of $W$, shows that the expected number of such successful pairs is $O_t(L^{-4})$, even allowing all prime/mark specifications.

For $1\le j\le10$ let $E_j$ be the retained rows satisfying all requirements common to $X_{j-1}$ and $X_j$. Write $P_j(v),J_j(v)$ for the prime and mark indicators at position $j$ of row $v$. Let $w\perp v$ mean that the two rows have no center in common. Define

$$
 D_j=\mathbb E_h\sum_{v\in E_j}(P_j(v)-J_j(v))
 \int_0^1\prod_{\substack{w\in E_j\\w\perp v}}
 \big(1-aP_j(w)-(1-a)J_j(w)\big)\,da .
$$

Then

$$
 \Pr(X_{10}>0)=\Pr(X_0>0)+\sum_{j=1}^{10} D_j+O_t(L^{-4}). \tag{5}
$$

Indeed differentiate one minus the product over all of $E_j$ and integrate. The exact derivative uses every $w\ne v$ as a competitor. Removing the competitors sharing a center costs at most the expected successful pair count just bounded, since all factors lie in $[0,1]$. This gives (5). In the coefficient of the difference, the target reading is required to pass the $x$ screen, but no test above $x$ at that center occurs. The unproved estimate is $\sum_j D_j=o(1)$. It asks for signed cancellation specifically at the competition weights displayed here. A comparison only between the average frequencies of the two outcomes does not provide this cancellation.

[Finite checks](../checks/check_band_marks.py) enumerate all 41 nontrivial block-size patterns, check the cycle inequality at representative exponents and test the derivative identity or overlap bound on every graph and choice of outcomes through four rows. [Output](../checks/check_band_marks.txt). These do not certify the analytic estimates.

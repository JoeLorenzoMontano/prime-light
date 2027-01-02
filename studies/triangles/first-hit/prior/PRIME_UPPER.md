# What can be bounded for genuinely prime readings?

This research draft gives explicit leading **upper** constants for the mean and the pair count. It uses a square of sieve weights over ideals in the step plane. It does not assert an asymptotic or a positive lower bound for simultaneous prime values. The constants are large and concern the limit. They are unsuitable as numerical error bars for the experiment through 250,000.

## 1. Result and its use

Use $\delta=\sqrt{-3}$, $\mathcal R=\mathbb Z[\delta]$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, and $N(z)=|z|^2$. Fix the centered-fives list $\mathcal P$ with $(1,\pm1)$ and $(5^i,\pm1),(5^i,\pm3)$ for $1\le i\le q$, where $q\ge1$ is fixed. Write $k=4q+2$, $m_* = 5^q$, $L=2\log S$. Choose a prime $h\equiv1\bmod 6$ uniformly in $S^2<h\le4S^2$ and take $H=c+d\delta$ of norm $h$. Count $Z=a+b\delta$, with $0<a\le R$, $|b|\le R$, for which the $k$ readings
$$
  N(mZ+r\delta H),\qquad (m,r)\in\mathcal P,
$$
are distinct primes above seven and different from $h$. Let $X$ be that count, $n_R=\lfloor R\rfloor(2\lfloor R\rfloor+1)$ and $\mu=C_{\mathcal P}n_R/L^k$. Define $\rho=\pi/(3\sqrt3)$, $t_p=p^2/|(\mathcal O/p\mathcal O)^\times|$, and $v_p$ as the fraction of $Z\bmod p\mathcal R$ for which no reading with $H=1$ vanishes modulo $p$. Use the previous normalization $C_{\mathcal P}=\rho^{-k}\prod_p t_p^k v_p$.

Let $B_s=2^s s!$. As $S\to\infty$, along any sequence $R\to\infty$, $R\le S/(4m_*)$, the proposed bounds are
$$
 \mathbb E X\le (B_{k+1}+o(1))\mu,\qquad
 \mathbb E[X(X-1)]\le (B_{2k+1}+o(1))\mu^2+O_k(\mu L^{-4}).
 \tag{1}
$$
The pair count here is **ordered**. For unordered pairs divide by two. The last term accounts for coincident translations between two different starts. At $R=tL^{k/2}$ for fixed $t>0$, $\mu\to\mu_0=2C_{\mathcal P}t^2$, so that term vanishes.

Three deductions clarify the remaining work.

* For $\mu\to0$, the difference between the mean and the fraction of scales covered is $O_k(\mu^2+\mu L^{-4})=o(\mu)$, since $0\le X-\mathbf1_{X>0}\le X(X-1)/2$. This is an absolute comparison and says nothing about whether either quantity is positive.
* At fixed $t>0$, if a future lower estimate gives just $\liminf\mathbb E X\ge a>0$, then $\liminf\Pr(X>0)\ge a^2/(a+B_{2k+1}\mu_0^2)$. Apply Cauchy–Schwarz and use monotonicity of $x^2/(x+b)$ for $x,b\ge0$. Consequently **one lower estimate** already suffices for positive-proportion success. An exact pair asymptotic is unnecessary for this weaker conclusion.
* If instead $\mathbb E X\to\mu_0$ and $\limsup\mathbb E[X(X-1)]\le\mu_0^2$ at each fixed $t$, the same argument gives the stronger lower bound $\mu_0/(1+\mu_0)$, tending to one with $t$. The upper inequality at constant one suffices. The current argument gives $B_{21}=107145471557284795514880000$ for ten readings, very far from one.

## 2. Shell and small primes

We count all prime-norm $H\in\mathcal R$ in the shell. Each eligible prime has four representatives $\pm H,\pm\bar H$ by unique factorization in the Eisenstein ring, with the condition $H\in\mathcal R$ selecting the class 1 modulo $2\mathcal O$ among unit classes there. Negation permutes offsets and conjugation also reflects $b$, so this weights the whole count correctly. The coordinate area of the shell is $V=\sqrt3\pi S^2$. The prime number theorem in the progression $1\bmod6$ gives
$$
 \#\{H:N(H)\text{ prime in shell}\}\sim C_0 V/L,\qquad C_0=2/(3\rho).
$$
There is no division by the number of representations after taking this ratio. Our bound on $R$ gives $|mZ+r\delta H|\ge\sqrt3|H|-S/2>|H|$, so a required prime always exceeds $h$ and any sieve threshold used below.

For a fixed tuple of $j=1$ or $2$ starts, temporarily suppose all centers $D=(m/r)Z_i$ are distinct. Adjoin zero for the step itself. Put $s=1+kj$. For a fixed large integer $z>10s+10m_*$ test all rational primes $p\le z$ exactly. Write $u_p$ for the unit fraction of $\mathcal R/p\mathcal R$ and $P_p(\mathbf Z)$ for the fraction of unit steps modulo $p\mathcal R$ at which the tuple survives. The retained fraction is
$$
 A_z=\prod_{p\le z}u_p P_p(\mathbf Z).
$$
Since $\mathcal R$ and $\mathcal O$ agree at odd primes, $t_pu_p=1$ there. At two the product is $2/3$. Thus
$$
 \frac{A_z}{C_0\rho^s}\prod_{p\le z} t_p^s
  =\mathfrak S_z(\mathbf Z)
  :=\rho^{-kj}\prod_{p\le z} t_p^{kj}P_p(\mathbf Z).
 \tag{2}
$$

## 3. A square over ideals

Clear the denominators of all centers with a fixed positive integer $Q$, taking $Q=3$ here. Let $\Delta$ be the product of $N(Q(D-D'))$ over unordered pairs of distinct centers, including zero. For each prime ideal $\mathfrak p$ above $p>z$ with $p\nmid\Delta$, the forbidden residues of $H$ modulo $\mathfrak p$ are $0$ and $-D/\delta$. They number exactly $s$, since all denominators are invertible and the centers remain different. A prime-norm success cannot occupy any forbidden residue when $\mathrm N\mathfrak p\le D_0=S^{1-\eta}$, $0<\eta<1$ fixed. Here $\mathrm N$ denotes ideal norm.

For each such ideal let $I_\mathfrak p$ be the indicator of a forbidden residue, $Q_\mathfrak p=\mathrm N\mathfrak p$, $\alpha_\mathfrak p=s/Q_\mathfrak p$, and set
$$
 g_\mathfrak p=\frac{\alpha_\mathfrak p-I_\mathfrak p}{1-\alpha_\mathfrak p},
 \qquad w_\mathfrak p=\frac{s}{Q_\mathfrak p-s}.
$$
These $g$ have residue mean zero and mean square $w$. Extend $g,w$ by products to squarefree ideals on this support, including the unit ideal. On a successful point $\sum_{\mathrm N\mathfrak d\le D_0} g_\mathfrak d=G$ where $G=\sum_{\mathrm N\mathfrak d\le D_0}w_\mathfrak d$. The sum over the shell of the square of the first sum, restricted to the small-prime survivors, equals
$$
 V A_z G+O_{z,s,\eta}(S^{2-\eta/2}).
 \tag{3}
$$

To see the main term, the complete residue mean of $g_\mathfrak d g_\mathfrak e$ vanishes unless $\mathfrak d=\mathfrak e$, and then equals $w_\mathfrak d$. This uses the Chinese remainder theorem for ideals, including both factors above a split rational prime. For the boundary error put $\mathfrak l=[\mathfrak d,\mathfrak e]$. At each factor of $\mathfrak l$, expand $g$ or $g^2$ as a constant of size $O_s(1/Q_\mathfrak p)$ plus a multiple of $I_\mathfrak p$ of size $O_s(1)$. A term involving indicators at the factors of $\mathfrak f\mid\mathfrak l$ has coefficient at most $C_s^{\omega(\mathfrak l)}\mathrm N\mathfrak f/\mathrm N\mathfrak l$. It occupies at most $s^{\omega(\mathfrak f)}$ residue classes modulo $\mathfrak f$.

For any one such class, including the small-prime filter, the count is $V A_z/\mathrm N\mathfrak f+O_z(S/\sqrt{\mathrm N\mathfrak f}+1)$. Indeed a class modulo $(\prod_{p\le z}p)\mathcal R$ is a union of two classes modulo $2(\prod_{p\le z}p)\mathcal O$. Combine with the odd ideal $\mathfrak f$ coprime to this modulus. The resulting cosets have a lattice fundamental cell of diameter $O_z(\sqrt{\mathrm N\mathfrak f})$ and comparable area to $\mathrm N\mathfrak f$, because all ideals of $\mathcal O$ are principal. Only cells touching one of the two circular boundaries cause a discrepancy.

Summing the expansion for each pair costs at most $C_s'{}^{\omega(\mathfrak l)}(S/\sqrt{\mathrm N\mathfrak l}+1)$ times a constant depending on $z$. There are at most $3^{\omega(\mathfrak l)}$ ordered pairs with that least common multiple. For each fixed $C$ and $\epsilon>0$, $C^{\omega(\mathfrak l)}\ll_{C,\epsilon}(\mathrm N\mathfrak l)^\epsilon$, by separating off the finitely many small prime ideals. The number of ideals with norm $\le x$ is $\rho x+O(\sqrt x)$ by triangular lattice counting and six generators per ideal. Thus for $\mathrm N\mathfrak l\le D_0^2$ the total error is $O_{z,s,\epsilon}((SD_0+D_0^2)D_0^{2\epsilon})$, proving (3) on choosing $\epsilon$ sufficiently small. The estimate is uniform in the tuple.

## 4. Size of the denominator

Let $G_0$ be the same sum with the exclusions $p\mid\Delta$ removed from the sieve definition, so that all ideals above $p>z$ are now allowed. Splitting each squarefree ideal into its excluded and nonexcluded parts gives
$$
 G_0\le G\, W_z,\qquad
 W_z=\prod_{\substack{p>z\\p\mid\Delta}}(1-s/p)^{-2}.
$$
This dominates both split and inert factors. The fixed-$z$ asymptotic is
$$
 G_0\sim
 \frac{\rho^s(\log D_0)^s}{s!}
 \prod_{p\le z}t_p^{-s}
 \prod_{\mathfrak p\mid p,\ p>z}
 \frac{(1-1/Q_\mathfrak p)^s}{1-s/Q_\mathfrak p}.
$$
The last product is convergent and at least one by Bernoulli's inequality.

Here is an elementary verification. The Dirichlet series of the weights at argument $w>0$ is $\zeta_K(1+w)^s$ times a correction. At a large ideal its correcting polynomial in $T=Q_\mathfrak p^{-w}$ is $(1+sT/(Q_\mathfrak p-s))(1-T/Q_\mathfrak p)^s$. All nonconstant coefficients sum in absolute value to $O_s(Q_\mathfrak p^{-2})$. The small-prime correcting factors are $(1-T/Q_\mathfrak p)^s$. Thus the correction coefficients are absolutely summable at $w=0$. The summatory function of the coefficients of $\zeta_K(1+w)^s$ is $\rho^s(\log x)^s/s!+O_s((1+\log x)^{s-1})$ for $x\ge1$. Start with $\sum_{\mathrm N\mathfrak a\le x}1/\mathrm N\mathfrak a=\rho\log x+O(1)$ by partial summation of the ideal count. For the induction convolve with $1/\mathrm N\mathfrak a$ and integrate the previous leading term against $\rho\,d\log u$ from 1 to $x$. Partial summation against the bounded remainder costs $O_s((1+\log x)^{s-1})$, as does convolution of the previous error. Dominated convergence in the correction convolution proves the formula.

Dividing (3) by $G^2$ and the prime-step count gives a bound for the probability of success at this tuple. After multiplication by $L^{s-1}$ it is at most
$$
 (1+o(1))\frac{2^s s!}{(1-\eta)^s}\,\mathfrak S_z(\mathbf Z)W_z + o(1).
 \tag{4}
$$
Here $L/\log D_0=2/(1-\eta)$ and the additive error tends uniformly to zero since $G\ge1$.

## 5. Averaging and overlaps

For fixed $z$, the mean of $\mathfrak S_z$ over the entire tuple box tends to $(\rho^{-k}\prod_{p\le z}t_p^k v_p)^j$. Indeed, conditional on a unit $H$, multiplying each midpoint by $H^{-1}$ permutes the residues. Independent choices of the midpoint variables then yield $v_p^j$. Removing the $O(n_R)$ nonseparated pairs does not affect the limit.

To discard $W_z$ as $z\to\infty$, we record the needed uniformity explicitly. Fix a large base cutoff $z_0$ including every prime dividing a nonzero coefficient in the finitely many cleared differences. For a difference $U=Q(D-D')$ and a squarefree integer $e$ supported above $z_0$, fixing all but a midpoint with nonzero coefficient leaves at most $2^{\omega(e)}$ choices of field divisibility conditions for $e\mid N(U)$. Within each choice the difference of any two possible midpoints has norm divisible by $e$. Their complex separation is at least $\sqrt e$. For $U\ne0$ this gives $O_k(2^{\omega(e)}R^2/e)$ choices by disk packing, since $e\le N(U)\ll_k R^2$. For each fixed power, expanding $\prod_{p\mid N(U),\,p>z_0}(1+C/p)$ and using this estimate reduces its mean to a convergent product $\prod_p(1+O_C(p^{-2}))$. Hölder over the finitely many differences therefore bounds every fixed moment of $W_{z_0}$ and the same product with any larger fixed coefficient. Also $\mathbb E_{\mathbf Z}\sum_{p\mid\Delta,\,p>z}1/p\ll_k\sum_{p>z}p^{-2}$ by the single-prime estimate. These averages are over separated tuples only.

At a large $p\nmid\Delta$, the factor $t_p^{kj}P_p$ is $1+O_k(1/p^2)$ using the $s$ forbidden residues, including zero, in each component. At a large prime dividing $\Delta$ it is bounded above by $1+O_k(1/p)$. Thus $\mathfrak S_z$ has bounded second moment uniformly in $z$ and $R$. The preceding estimates give $W_z-1\to0$ in mean square uniformly as $z\to\infty$, by convergence in probability and bounded fourth moments. Cauchy–Schwarz removes $W_z$ from the averaged (4). Send $S\to\infty$ first, then $z\to\infty$, then $\eta\downarrow0$.

Finally a nonseparated pair of distinct starts must be a positive rational dilation because $a>0$. An equal center with absolute offsets 1 and 3 forces one norm to equal nine times the other, impossible at success. All remaining shared centers imply a ratio $5^u$ with integer $u\ne0$, from a finite list. The two rows of positive multipliers $\{5^i:0\le i\le q\}$ and $\{5^i/3:1\le i\le q\}$ each gain at least one new member under a nonzero shift of exponents. Counting negatives as well gives at least $k+4$ distinct reading centers. Retain one reading per center and repeat (3)–(4) with this number plus one for $s$. The root midpoint is the only free variable and the other is its fixed rational multiple. For upper bounds take fixed $z,\eta$ and use the same packing estimate in this one variable, clearing the additional fixed denominators. These pairs contribute $O_k(n_R/L^{k+4})$, proving (1).

## Perspective

For the corresponding rational-integer constant see T. Dubbe, [*Explicit Bounds for Prime k-Tuplets*, Theorem 1](https://arxiv.org/pdf/2409.04261#page=1). The proof here works with ideals and counted step points, with no appeal to a rational prime-tuple theorem. Run [check_upper.py](check_upper.py) with Python 3.10 or later to check local counts, the normalization, the complete-residue square and the first few Euler coefficients. These checks address finite identities only.

The only distribution result used for the true-prime denominator is the [prime number theorem in arithmetic progressions for fixed modulus](https://www.math.purdue.edu/~sahay5/mth598.pdf#page=9). This is an internal derivation for review, with no claim of novelty.

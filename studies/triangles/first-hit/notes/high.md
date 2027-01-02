# Higher twists by grouping the factors

## 1. Statement

Use the boxes and models of (T1), but fix $0<\eta<1/4$ and allow any fixed upper frequency power $S^D$. Take $L=\log S$, $J=\log L$ and let $B$ denote $\exp(J^C)$ for fixed, possibly changing $C$. Choose fixed
$$
 \eta<\theta<1/4,\qquad 2\eta<\zeta<\min(2\theta,4/5).
$$
For $T=|t|+|m|\in[S^\zeta,S^D]$, $m$ integral and $t$ real, the sum over any subrectangle of a box $|w-c|\ll R$, with an optional coordinate class of modulus $q\le B$, of
$$
 \Lambda_K(w)\exp(i t\log Nw+i m\arg w)
$$
is $\ll R^2\exp(-L^{1/20})$. The same holds for either model in (T1), when a retained conductor is $\le B$ with a possibly larger fixed exponent. The estimate here is uniform in $c$ with $|c|\asymp S$.

Replace the rectangle by a smooth function $g((w-c)/R)$ supported in an enlarged box, at cost $\ll R^2\exp(-2L^{1/20})$ by lattice counting and the pointwise $O(L)$ bound. Use transition thickness $R\exp(-L^{1/12})$ and derivatives of each fixed order $j$ bounded by $O_j(\exp(j L^{1/12}))$ in the scaled variable. This includes thin rectangles. Nonunits modulo $q$ have at most $O(L^3)$ total prime weight, from powers over its prime divisors. Expand a unit class in the finite multiplicative characters at cost $\le q^2$. Each such character is extended by zero on nonunits.

## 2. Cancellation for a long smooth variable

Suppose $|v|\asymp P$ with $P\gg S^{2\theta}$ and $|u|P\asymp S$. For fixed $u$, the relevant $v$ lie in a disk of diameter $O(P/U)$. A sum there with the smooth cutoff, an annular restriction and a finite character of modulus $\le B$ satisfies
$$
 \left|\sum_v \chi(v)\exp(i t\log N v+i m\arg v)\,g((uv-c)/R)\right|
 \ll (P/U)^2 S^{-c_1}
$$
for some fixed $c_1>0$. A log-norm factor is also allowed. Split into classes and sum along an appropriate lattice direction. If $p=\log P/L$, $t_0=\log T/L$, choose a bounded integer $k\ge2$ such that $k\eta<t_0< kp$ with both gaps bounded below by a positive constant. The intervals $(k\eta,2k\theta)$ overlap for successive $k\ge2$, and finitely many cover the compact interval $[\zeta,D]$ with slack. The $O(1/L)$ adjustments in $p$ are harmless.

The $k$th derivative of the phase in direction $\ell$ is
$$
 \Re\big((2t-i m)(-1)^{k-1}(k-1)!(\ell/v)^k\big).
$$
For each $k$ two fixed primitive lattice directions whose $k$th powers are linearly independent over the reals suffice. Choose the better one at $c/u$. On the whole disk the magnitude remains comparable to $T/P^k$ by $1/U=o(1)$. Restriction to a class multiplies it by the modulus to power $k$. The length scale $H=P/(Uq)$ in that class satisfies $H\gg S^{c_2}$, and the derivative size $\lambda$ satisfies $\lambda\ll S^{-c_2}$ and $\lambda H^k\gg S^{c_2}$ for fixed $c_2>0$.

Here is the required form of the classical [van der Corput derivative test](https://ora.ox.ac.uk/objects/uuid%3A18acb1dd-6b8b-43a7-8205-2b97a6da55fb/files/md99f066b322997f619c4e9e272ebd878#page=1). Under these three power margins one saves a power relative to $H$ on any interval of length $O(H)$. For $k=2$ use $O(H\sqrt\lambda+1/\sqrt\lambda)$. For the induction, choose a differencing range strictly between $\max(1,1/(\lambda H^{k-1}))$ and $\min(H,1/\lambda)$ with power margins, possible by the inequalities. All but a power-small fraction of shifts then have differences with derivative of order $k-1$ comparable to the shift times $\lambda$, by constant sign, satisfying the new margins. Apply induction in the van der Corput inequality with trivial bounds for shorter shifts. Very short original intervals may likewise be bounded trivially. Summation by parts absorbs the total variation $S^{o(1)}$ on a line. The annular restriction gives at most two intervals. Summing over $O(H)$ lines per class and over the classes proves the estimate.

A variant on a full dyadic annulus $P\le|v|\le2P$, without the local cutoff, saves a power whenever $P\ge S^\epsilon$ and $S^\epsilon\le T\le S^{D'}$ for fixed $\epsilon,D'>0$. Cover the annulus by finitely many disjoint small sectors and radial pieces, choosing a good direction in each. Use any sufficiently large fixed $k$ so that $T/P^k$ saves a power. Now $H=P/q$, so the other derivative margin follows from $T\ge S^\epsilon$. Cutting off at any intermediate radius preserves the bound. This is the full-annulus bound for the functions $1,\log N$ used below.

## 3. Decomposition

Fix an integer $r$ with $1/r<\theta$. On ideals with generator size $\le C S$ let $\mu_0$ denote Möbius restricted to generator size $\le(C S)^{1/r}$ with $C$ large. With ideal convolution and $\boldsymbol 1$ constant one, we have
$$
 \Lambda_K=\sum_{j=1}^r(-1)^{j-1}\binom rj
 \mu_0^{*j}*\boldsymbol 1^{*(j-1)}*\log N .
$$
Indeed the $r$th convolution power of the identity minus $\mu_0*\boldsymbol 1$ vanishes on these ideals, and $\boldsymbol 1*\Lambda_K=\log N$. Pass to element products, dividing by $6^{2j-1}$ for unit choices. Split the factors dyadically in generator sizes $P_i$, including the cutoffs on the Möbius factors. There are only $O(L^{2r})$ choices and $\prod_i P_i\asymp S$ in relevant ranges. The finite character and the archimedean twist distribute over the factors.

If any $P_i\ge S^{2\theta}$, it is a smooth factor. Use §2 first and sum trivially over all others. The loss $\prod_{j\ne i}O(P_j^2)$ times log powers gives a bound $\ll R^2 S^{-c_1/2}$. Otherwise we claim that one individual factor of size $P\ge S^\epsilon$ can be reserved while the rest split into two groups of sizes $A,B'$ each at least $S^\theta$, where $\epsilon>0$ is sufficiently small in terms of $r,\theta$.

To see this, write the sizes as powers of $S$. If a factor has exponent in $[\epsilon,\theta]$, reserve it. More than $3\theta$ remains. A single exponent $\ge\theta$ is then a valid first group since it is below $2\theta$, or greedily accumulate smaller exponents to reach $[\theta,2\theta)$. Otherwise at least three exponents exceed $\theta$, since $4\theta+2r\epsilon<1$ can be arranged. Reserve one of those three and use the other two in different groups, distributing any remaining factors arbitrarily.

## 4. A local Fourier integral

Use log norm and angle to expand the smooth cutoff by Fourier inversion. With measure $ds$ and sum over $n\in\mathbb Z$ its transform is bounded for each fixed $j$ by
$$
 C_j U^{-2}\left(1+\frac{|s|+|n|}{U\exp(L^{1/12})}\right)^{-j}.
$$
The support has area $O(U^{-2})$ in these coordinates. The derivative bounds and integration by parts give the estimate, with a local angular lift if necessary. Truncate at $|s|,|n|\le V=S^\nu$ for $\eta<\nu<\min(\theta,\zeta)$. The tail saves any prescribed power even after trivial summation. The twist parameters in each resulting product are $t+s,m+n$ up to a harmless choice of signs. Their combined size is still comparable to $T$.

The reserved factor contributes at most $O(P^2\exp(-L^{0.17}))$ pointwise, by §2 on the full annulus for a smooth factor and by (M) for a Möbius factor. For (M), the six associates sum to zero unless the finite and angular characters are compatible, in which case they give six times the ideal sum.

Each group of size $A$ has element coefficients with squared sum $O(A^2 L^{O(1)})$. Their absolute values are bounded by a fixed multiple of a fixed-order ideal divisor function times a log power. The square of the $r'$-fold divisor function is bounded by the $(r')^2$-fold version by counting pairs of ordered factorizations prime by prime via nonnegative integer matrices with prescribed margins. Summation by convolution gives the claimed bound.

Apply (D2) on the spectral square of side $2V$ to the group polynomial, absorbing all fixed phases into its coefficients. The estimate applies to lattice elements as well as ideals by the identical spacing argument with all generators. Its joint $L^2$ norm is
$\ll(V+A)A L^{O(1)}\ll A^2 L^{O(1)}$, and similarly for $B'$. By Cauchy–Schwarz and the supremum of the cutoff transform, the total contribution on this range is
$$
 \ll U^{-2}(P A B')^2 L^{O(1)}\exp(-L^{0.17}).
$$
This gives the stated bound with room for the dyadic and finite character costs.

## 5. The model

Expand the indicator of avoiding all prime ideals over $p\le Q$ by inclusion-exclusion through order $\lceil L^{1/5}\rceil-1$. The unsigned next order, even with the model prefactor, has mean $\ll L^{O(1)}(O(\log L))^{\lceil L^{1/5}\rceil}/\lceil L^{1/5}\rceil!$ on complete residues. The number and periods of the terms are $S^{o(1)}$, so the usual tiling error on a box is negligible. For each term write $w=uv$ with $u$ a generator of the product ideal and $|u|=S^{o(1)}$. The factor $v$ has size comparable to $S/|u|$, so §2 applies. For a retained conductor of norm $F$, split $v$ into coordinate classes modulo $qF$. Both the original coordinate restriction on $uv$ and its character value are then fixed, even if $u$ is a nonunit. Any exceptional character is periodic with modulus $\le B$ in this application, and its norm power has bounded size and variation on the box. Summing the power savings over $S^{o(1)}$ terms is harmless.

Together with (T1), using any fixed spectral exponent strictly between $\zeta$ and $4/5$ in the proof there, this handles twists up to $S^D$ on average over the boxes. More explicitly take $\tau\in(\zeta,4/5)$ in that proof and replace the frequency bound there by $S^\zeta$. Only the power gap between this bound and $S^\tau$ is needed.

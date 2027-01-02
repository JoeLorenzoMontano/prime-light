# An averaged estimate for twists by norm and angle

## 1. The estimate

Write $\mathcal O=\mathbb Z[(1+\sqrt{-3})/2]$, $Nw=|w|^2$ and $\rho=\pi/(3\sqrt3)$. Use the indicated integral basis for coordinates and Lebesgue measure $dw$ giving the lattice covolume one. Let $\Lambda_K(w)$ denote the ideal von Mangoldt weight of $(w)$, with value zero at zero. Fix $d\ge1$, $\eta>0$ with $(d+1)\eta<4/5$, and set
$$
 L=\log S,\qquad J=\log L,\qquad U=S^\eta,\qquad R=S/U,\qquad Q=\exp(L^{1/10}).
$$
Take squares $B_c$ of side $\asymp R$ with $|c|\asymp S$ whose fixed enlargements have bounded overlap. Thus there are $O(S^2/R^2)$ squares. Define
$$
 t_p=\frac{p^2}{|(\mathcal O/p\mathcal O)^\times|},\qquad
 W_Q(w)=\rho^{-1}\prod_{p\le Q}t_p\,
 \mathbf1_{\gcd(Nw,\prod_{p\le Q}p)=1}.
$$

Among primitive finite real Hecke characters of conductor norm $F\le Q^2$, mark a real zero $\beta>1-L^{-3/4}$ if one exists. It is unique and simple for large $S$ by §2. Denote its character by $\chi$, its conductor by $\mathfrak f$ and its element values by $\chi(w)=\chi((w))$, zero on nonunits. Fix $C,K>0$. Use the following two versions of the estimate.

* If the zero exists and $F\le\exp(J^K)$, keep it and use $W^*(w)=W_Q(w)(1-\chi(w)(Nw)^{\beta-1})$ on the annulus. Here $C,K$ are arbitrary fixed positive constants.
* If there is no marked zero or $F>\exp(J^K)$, use $W^*=W_Q$ and take $2C<K$. When no zero exists the estimate holds for every fixed $C$.

Put $M=U^{d+1}\exp(J^C)$. For a subrectangle $B\subset B_c$, an integer $1\le q\le\exp(J^C)$, a coordinate class $z\bmod q\mathcal O$, and $|t|,|m|\le M$, we claim
$$
 \frac1{S^2}\sum_c \ \sup_{B,q,z,t,m}
 \left|\sum_{\substack{w\in B\cap\mathcal O\\w\equiv z\bmod q\mathcal O}}
  (\Lambda_K(w)-W^*(w))
  \exp\!\big(i t\log Nw+i m\arg w\big)\right|
 \ll \exp(-L^{1/20}). \tag{T1}
$$
The choices inside the supremum may depend on the square. One may take $t$ real and $m$ integral, or even $m$ real on a continuous local branch. For principal angles one can first split along the real axis and choose the boundary convention there. The same argument works for the resulting pieces. All constants may depend on the fixed parameters and geometric bounds.

**Special case $d=1$.** For $2\eta<4/5$, (T1) controls all twists with $|t|,|m|\le U^2\exp(J^C)$ under the same two conventions for $W^*$. The proof below requires only this upper bound on the frequencies in this case.

## 2. Zero-free input and the exceptional character

Choose $(d+1)\eta<\tau<4/5$ and put $T=S^\tau$. For each primitive finite **element** character $\vartheta$ of conductor $\mathfrak g$ with $N\mathfrak g\le Q^2$, take all integers $k$ for which $\vartheta(u)e^{ik\arg u}=1$ on the six units. The ideal character
$$
 \psi_k((w))=\vartheta(w)e^{ik\arg w}
$$
is well defined since all ideals are principal. Its finite conductor is $\mathfrak g$. Indeed descent to a proper divisor would force $\vartheta$ to be trivial on the corresponding kernel of reduction on units, by testing generators congruent to one at the smaller modulus.

For clarity about the angular parameter, choose a prime ideal $\mathfrak p_7$ above 7. Reduction identifies the six units with $\mathbf F_7^\times$ since no difference of distinct units has norm as large as 7. The inverse of this identification gives a residue character $\vartheta_1$ with $\vartheta_1(u)=u^{-1}$. Then $\lambda((w))=\vartheta_1(w)e^{i\arg w}$ has angular type one. On ideals prime to $[\mathfrak g,\mathfrak p_7]$, the character $\psi_k\lambda^{-k}$ is a finite ray class character. This realizes even and odd indices with one angular generator at a modulus of norm at most $7N\mathfrak g$. Extra Euler factors have no zeros in $\Re s>0$.

For $|k|,|\Im s|\le T$, all nontrivial zeros of $L(s,\psi_k)$ satisfy
$$
 1-\Re s\ge L^{-3/4} \tag{T2}
$$
except for the marked zero, which can occur only when $k=0$ and $\vartheta=\chi$ on elements. For large angular index or height use [Coleman's Theorem 2](https://doi.org/10.1112/S0025579300013000), as stated in [Khale et al., Theorem 2.5](https://arxiv.org/pdf/2008.09677#page=10). Conjugate for negative heights if needed. The denominator of the zero-free width is $O(\log(3Q)+L^{2/3}(\log L)^{1/3})=o(L^{3/4})$.

Here are details for bounded angular index and height. Write $D_\psi=-L'/L(\,\cdot\,,\psi)$, set $b=L^{-2/5}$, $x=1+b$, and suppose $\sigma+i\gamma$ violates (T2). The trivial character is covered by the fixed Dedekind zeta function's nonvanishing on $\Re s=1$ and compactness. Otherwise positivity of $3+4\cos v+\cos 2v$ gives
$$
 0\le 3D_1(x)+4\Re D_\psi(x+i\gamma)+\Re D_{\psi^2}(x+2i\gamma),
 \qquad \psi=\psi_k ,
$$
using the full zeta function in $D_1$ and omitting ramified factors from $\psi^2$. Local partial fractions give an upper bound
$$
 \frac3b-\frac4{x-\sigma}
 +\mathbf1_{\psi^2\ {\rm principal}}\Re\frac1{b+2i\gamma}
 +O(\log(3Q)).
$$
Indeed all nearby zeros enter with nonpositive real part. The error follows from the functional equation and local zero count as in [the density argument](density.md) with bounded spectral parameters, and omitting Euler factors costs $O(\log(3Q))$. Since $x-\sigma=b(1+o(1))$, this is negative unless $\psi$ is real and $|\gamma|\le b$. A real character has $k=0$ by uniqueness of angular type. If $0<|\gamma|\le b$, its conjugate zero gives the further term $-4\Re(1/(x-\sigma+2i\gamma))\le-(4/5+o(1))/b$, again impossible.

For the remaining real zeros use the [Page and Siegel bounds in Khale et al., Lemmas 3.1–3.2](https://arxiv.org/pdf/2008.09677#page=17). The Page width $\gg1/\log(Q^2)$ contains our interval, giving uniqueness and simplicity. Siegel gives $1-\beta\gg_\epsilon F^{-\epsilon}$. Consequently, for every fixed $A>0$, any marked character has $F>L^A$ for all sufficiently large $S$, by taking $\epsilon A<3/4$. The threshold need not be effective.

## 3. Smoothing and the model mean

Put $h_0=R\exp(-L^{3/40})$. Replace the indicator of $B$ by its convolution with a nonnegative smooth mollifier of mass one and radius $h_0$. Write $u$ for this cutoff times the twist in (T1). Its modulus is at most one. Its derivatives of order $j$ are $O_j((h_0^{-1}+M/S)^j)$ on the enlarged square. The change in either original sum is $O((Rh_0+R)L^{O(1)})$ by counting lattice points in boundary strips. This is uniform even for narrow subrectangles. Here $\prod_{p\le Q}t_p\ll(\log(2Q))^2$ by $t_p\le(1-1/p)^{-2}$ and Mertens' estimate. In splitting a branch cut one smooths each piece with the angle continued across its boundary.

Write $\Phi_q=|(\mathcal O/q\mathcal O)^\times|$. For a unit class $z$ the model sum with weight $u$ is
$$
 \frac1{\rho\Phi_q}
 \left(\int u(w)\,dw-
   \mathbf1_{\rm kept,\ \mathfrak f\mid(q)}\chi(z)
       \int u(w)(Nw)^{\beta-1}\,dw\right)
 +O(R^2e^{-L^{1/10}}). \tag{T3}
$$
The second term is omitted unless both conditions hold. For a nonunit class the model vanishes, since $q<Q$ eventually.

To compute the complete mean, use the common multiple of $(q)$, the retained conductor if present, and the ideals $(p)$ for $p\le Q$. Every underlying rational prime is at most $Q$ for large $S$. The complete probability of being a unit is exactly $\prod_{p\le Q}t_p^{-1}$. Conditioned on that event, the residues are uniform on the unit group. Reduction onto the units modulo $(q)$ is surjective. Averaging the lifted $\chi$ over the fiber above $z$ gives zero unless it is trivial on the kernel, equivalently $\mathfrak f\mid(q)$ by primitivity. In the latter case its average is $\chi(z)$. This proves the coefficients of both integrals, including when the two moduli have common prime factors.

To transfer this mean to the box, truncate inclusion-exclusion on the failures $p\mid Nw$ at order $r-1$, $r=\lceil L^{1/5}\rceil$. The absolute remainder is bounded by the sum of order-$r$ intersections, with the prefactor and bounded weights. On complete residues one can discard the class condition for this upper bound. The failure probabilities $1-t_p^{-1}\le2/p$ multiply at distinct primes. Thus the relative error is at most
$$
 L^{O(1)}\frac{(O(\log\log Q))^r}{r!}=o(e^{-L^{1/10}}).
$$
There are $\exp(O(L^{3/10}))$ terms including the remainder bound. Each periodic arithmetic factor has an integer period dividing $qF_0\prod_{p\ {\rm selected}} p$, where $F_0=F$ if kept and $1$ otherwise, since $F\mathcal O\subseteq\mathfrak f$. All these periods are $\le\exp(O(L^{3/10}))$. Tile by complete squares of each period and compare with the integral of the smooth weight. The same derivative bound applies after multiplication by $(Nw)^{\beta-1}$. For the unsigned remainder use the enlarged square itself. The summed variation and boundary cost, divided by $R^2$, is
$$
 \ll \exp(O(L^{3/10}))(h_0^{-1}+M/S+1/R),
$$
which saves a power of $S$. In particular the oscillation of the twist across a period is negligible even at the largest allowed $M$. This proves (T3) without tiling by the full product of primes.

## 4. One spectral truncation for all twists

In a nonunit class only prime ideal powers over primes dividing $q$ contribute to the true weight, at cost $O(L^3)$ including the six associates. For a unit class expand the indicator in characters $\theta\bmod q\mathcal O$ with coefficients $\overline{\theta(z)}/\Phi_q$. Replacing each $\theta$ by its inducing primitive finite character $\vartheta$ also costs $O(L^3)$ per character before multiplication by this coefficient.

For this primitive part define
$$
 \mathcal F_k(s)=\frac1{2\pi}\int_0^{2\pi}\int_0^\infty
 u(\sqrt x\,e^{i\phi})e^{-ik\phi}x^{s-1}\,dx\,d\phi .
$$
Mellin and Fourier inversion, followed by summing over associates, give
$$
 \sum_{w\in\mathcal O}\Lambda_K(w)\vartheta(w)u(w)
 =6\sum_{k\ {\rm compatible}}\frac1{2\pi i}
 \int_{\Re s=2}D_{\psi_k}(s)\mathcal F_k(s)\,ds .
$$
For $-1/4\le\sigma\le2$ integration by parts in log norm and angle gives, for every fixed $j$,
$$
 |\mathcal F_k(\sigma+iv)|\ll_j R^2 S^{2\sigma-2}
 \left(1+\frac{|k|+|v|}{1+S/h_0+M}\right)^{-j}.
$$
Indeed the polar support in those variables has area $O(R^2/S^2)$ and each derivative costs $O(1+S/h_0+M)$. The denominator is $S^{(d+1)\eta+o(1)}$, below $T$ by a power.

Shift to $\Re s=-1/4$. The [imaginary quadratic functional equation](https://math.mit.edu/~hao_peng/Hecke_L_Imaginary_Quadratic.pdf#page=5) bounds $D_{\psi_k}$ there by $O(\log(3Q(3+|k|+|v|)))$. For each $k$ the unit-interval zero count and local partial fractions allow horizontal sides avoiding zeros by an inverse log distance. Specifically, Jensen's formula on fixed disks about $2+iv$ gives $O(\log(3N\mathfrak g(3+|k|+|v|)^2))$ zeros on each unit segment of heights. The Euler product gives a lower bound at the center and the functional equation gives polynomial growth on larger fixed disks after removing the possible pole. The same disk argument for the logarithmic derivative gives the local partial fractions used above.

The transform decay makes the contribution outside $|k|,|v|\le T$ smaller than any fixed power of $S^{-1}$ by increasing $j$. The remaining vertical integral and any trivial zero at zero cost $O(R^2 S^{-2}T^2 L^{O(1)})$. The pole at 1 occurs only for the principal character and $k=0$. Since the Euclidean lattice cell has area $\sqrt3/2$,
$$
 6\mathcal F_k(s)=\rho^{-1}\int u(w)(Nw)^{s-1}e^{-ik\arg w}\,dw.
$$
Thus the pole supplies the first integral of (T3) after expansion. A marked zero occurs in the expansion precisely when its conductor divides $(q)$, and then in exactly one character, with $k=0$. Its sign is negative and its coefficient uses $\overline{\chi(z)}=\chi(z)$, giving exactly the second integral. In the omitted case $F>\exp(J^K)$ and $2C<K$ imply $F>q^2$, so the zero cannot occur.

For every primitive part that arises, let
$$
 P_\vartheta(w)=
 \sum_{\substack{k\ {\rm compatible}\\ |k|\le T}}
 \ \sum_{\substack{\omega=\sigma+i\gamma\ {\rm nontrivial}\\
       L(\omega,\psi_k)=0,\ |\gamma|\le T}}^{\prime}
 (Nw)^{\omega-1}e^{-ik\arg w}.
$$
The prime removes the marked zero. Other zeros are counted with multiplicity. The remaining zero term for that primitive part is $-\rho^{-1}\int u(w)P_\vartheta(w)\,dw$. Its spectral set is independent of the square, the subrectangle and the twist.

## 5. Averaging the remaining zeros

Let $\mathcal A$ be a fixed-shape annulus at scale $S$ containing the enlarged squares. For each primitive part, taking absolute values inside the last integral and using bounded overlap gives
$$
 \sum_c\sup_{B,t,m}\left|\int uP_\vartheta\right|
 \ll \int_{\mathcal A}|P_\vartheta(w)|\,dw .
$$
There is no discretization of the twist parameters. Majorize the annulus by a smooth radial cutoff in $Nw/S^2$. Angular integration in the square kills unequal $k$. For equal $k$ integrate twice by parts in $\log(Nw/S^2)$. The kernel on two zeros is bounded by
$$
 \ll S^2 S^{-2(1-\sigma)} S^{-2(1-\sigma')}
             (1+|\gamma-\gamma'|)^{-2}.
$$
The last factor has row sums $O(L)$ by the unit-interval count. Cauchy–Schwarz therefore gives
$$
 \int_{\mathcal A}|P_\vartheta(w)|\,dw
 \ll S^2 (L Z_\vartheta)^{1/2},\qquad
 Z_\vartheta=\sum_{k,\omega}' S^{-4(1-\Re\omega)} .
$$

Zeros with $\Re\omega<1/2$ contribute $O(S^{-2}T^2L)$ to $Z_\vartheta$. For the others use strips of real width $1/L$ starting at $\sigma\ge1/2$. By [(D1)](density.md) the contribution of each is
$$
 \ll Q^{O(1)}L^{O(1)}
      \exp\!\big(-(4-5\tau)(1-\sigma)L\big).
$$
Here $N\mathfrak g\le q^2\le Q^2$. For each nonempty strip (T2) gives $(1-\sigma)L\ge L^{1/4}$. Since $4-5\tau>0$ and $\log Q=L^{1/10}$, the sum is $\ll\exp(-c_1 L^{1/4})$ for some fixed $c_1>0$.

Finally bound the supremum over $q$ by summing over $q$ and take the absolute values of the character coefficients. For each $q$ these sum to one independently of $z$. The factor $\exp(J^C)$ is absorbed by the spatial saving. The model, contour, nonunit and smoothing errors also satisfy (T1) after summation over the $O(S^2/R^2)$ squares. This proves the estimate in both cases.

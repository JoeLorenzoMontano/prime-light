# High twists of the ideal Möbius function

**Lemma.** Put $\mathcal O=\mathbb Z[(1+\sqrt{-3})/2]$, $L=\log S$, $J=\log L$. Fix $\epsilon,C>0$. Let $S^\epsilon\le M\le S^2$ and let $\vartheta$ be any character modulo $q\mathcal O$, $1\le q\le\exp(J^C)$ an integer, extended by zero on nonunits. For $m\in\mathbb Z$ satisfying $\vartheta(u)e^{im\arg u}=1$ on the six units, set $\psi_m((w))=\vartheta(w)e^{im\arg w}$. Uniformly for real $t$ with $S^\epsilon\le |m|+|t|\le S^C$ and every subinterval $I\subseteq[M^2,4M^2]$,
$$
 \left|\sum_{N\mathfrak a\in I}
 \mu(\mathfrak a)\psi_m(\mathfrak a)(N\mathfrak a)^{it}\right|
 \ll_{\epsilon,C} M^2\exp(-L^{0.18}). \tag{M}
$$
The sum runs over nonzero integral ideals and $\mu$ is ideal Möbius. Primitivity is unnecessary.

**Proof.** Write $\mathcal L(s)=L(s,\psi_m)$, $H=\exp(L^{3/10})$, $\delta=L^{-3/4}$ and $\kappa=1+1/L$. For $|v|\le H$ put $y=v-t$ and $s_0=1+\delta/8+iy$. On the disk $|s-s_0|\le\delta$ we have $S^\epsilon/2\le |m|+|\Im s|\le 2S^C$ for large $S$. By [Coleman's zero-free region](https://doi.org/10.1112/S0025579300013000), as stated in [Khale et al., Theorem 2.5](https://arxiv.org/pdf/2008.09677#page=10), $\mathcal L$ has no zeros there. Indeed the denominator of the width is $O_C(J^C+L^{2/3}(\log L)^{1/3})=o(\delta^{-1})$ by the angular normalization in [twists.md §2](twists.md). A real exceptional zero and the possible pole both require $m=0$ and height zero. The omitted Euler factors of an imprimitive character have zeros only on $\Re s=0$.

On this disk we have $\log|\mathcal L(s)|\le c_C L^{1/4}$ for a fixed $c_C>0$. To see this, take the inducing primitive function $\mathcal L_*$, of finite conductor norm at most $q^2$. On $\Re s=1+\delta$ its modulus is $\ll\delta^{-1}$ by absolute convergence. On $\Re s=-\delta$ the [functional equation](density.md) and Stirling's bound give
$$
 |\mathcal L_*(s)|\ll \delta^{-1}
  [q(2+|m|+|\Im s|)]^{1+2\delta}.
$$
Apply the three-lines theorem after multiplying by $\exp((s-iy)^2)$ and, if there is a pole, by $(s-1)/(s+2)$. The Gaussian permits replacing $|\Im s|$ by $|y|$ in the boundary bounds up to an absolute constant. Both multipliers have bounded reciprocals on the disk in the cases where used. Interpolation on the strip and absolute convergence to its right bound the primitive function on the disk by $\delta^{-1}[q(2+|m|+|y|)]^{O(\delta)}$ up to constants. Restoring the missing Euler factors adds $O(\log(2q))$ to the logarithmic upper bound, proving the claim.

Choose the analytic branch $f=\log\mathcal L$ on the disk matching the Euler series at $s_0$. On the concentric disk of radius $\delta/16$ that series gives $|f|\le\log\zeta_{\mathbb Q(\sqrt{-3})}(1+\delta/16)\ll\log L$. Borel–Carathéodory on the full disk now gives $|f|\ll_C L^{1/4}$ on radius $\delta/2$. Hadamard's three-circles theorem at radius $\delta/4$ gives the geometric interpolation with weights $1/3,2/3$. Consequently, uniformly for $1-\delta/8\le\sigma\le\kappa$ and $|v|\le H$,
$$
 |\mathcal L(\sigma+i(v-t))^{-1}|
 \le \exp\!\left(O_C(L^{1/6}(\log L)^{1/3})\right).
$$

For $M^2\le X\le4M^2$ the sum through $X$ equals
$$
 \frac1{2\pi i}\int_{\kappa-iH}^{\kappa+iH}
 \frac{X^s}{s\,\mathcal L(s-it)}\,ds
 +O(XL/H+\sqrt X).
$$
Indeed the truncated Perron kernel at $n=N\mathfrak a$ has error $O((X/n)^\kappa\min(1,(H|\log(X/n)|)^{-1}))$, with the minimum taken as one at equality. Outside $[X/2,2X]$ absolute convergence costs $O(XL/H)$. Within this range the number of ideals with $|n-X|\le D$ is $O(D+\sqrt X)$ by counting lattice generators in an annulus. Apply this first at $D=X/H$, then on doubling shells weighted by $O(X/(HD))$. This also handles either endpoint convention.

Shift to $\Re s=1-\delta/8$. The reciprocal bound controls both horizontal sides and the new vertical integral, giving total size
$$
 \ll \exp\!\left(O_C(L^{1/6}(\log L)^{1/3})\right)
 \left(X/H+X^{1-\delta/8}\log(2H)\right).
$$
Since $\delta\log X\ge 2\epsilon L^{1/4}$, this and the truncation error are $\ll_{\epsilon,C} X\exp(-L^{0.18})$. Subtract the endpoint sums to obtain (M).

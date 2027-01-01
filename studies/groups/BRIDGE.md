# From a band of zeros to a local sum on an arithmetic progression

This lemma applies the classical explicit formula to a window that narrows as the target integer grows. It explains which arithmetic quantity the spectral readout estimates. The main result uses the full complex positions of the nontrivial zeros. The specialization to a scan of critical-line heights requires an additional hypothesis about the zeros included in the band.

## Statement and conventions

Fix a positive integer $q$, including the case $q=1$. Let the integer $n$ tend to infinity through values coprime to $q$, and put $h=q/n$. Use a real even smooth function $W$ supported in $(-\Omega,\Omega)$ with $0<\Omega<\pi$. Define

$$
K(y)=\frac{1}{2\pi}\int_{\mathbb R}W(v)e^{-ivy}\,dv,
\qquad W(v)=\int_{\mathbb R}K(y)e^{ivy}\,dy.
$$

The proof also covers the finite-smoothness windows specified below. Let $\Lambda$ be the von Mangoldt function. For $m\ge2$ put $b_m=\Lambda(m)/\log m$, extending by zero to all other integers. Thus $b_p=1$, $b_{p^a}=1/a$ for prime $p$ and $a\ge2$, and all other entries vanish.

For each Dirichlet character $\chi$ modulo $q$, take the primitive character $\chi^*$ inducing it. For the principal character use conductor one and the Riemann zeta function. Write $\rho=\beta+i\gamma$ for a nontrivial zero of $L(s,\chi^*)$, with multiplicity. Include both signs of $\gamma$ and any real zeros. Define

$$
Z_\chi(n)=\sum_{\rho} n^\rho
\left[W(h\gamma)-ih(\beta-1/2)W'(h\gamma)\right].
$$

The sum is finite because both weights vanish outside the chosen band. Unconditionally for fixed $q$,

$$
\begin{aligned}
\sum_{j\in\mathbb Z}b_{n+qj}K(j)
={}&\frac{q W(0)}{\varphi(q)\log n}
-\frac{h}{\varphi(q)\log n}\sum_{\chi\bmod q}\overline{\chi(n)}Z_\chi(n) \\
&-E_q(n)+O_{q,W,\eta}(n^{-1/2}).
\end{aligned}
$$

The correction $E_q(n)$, defined in Section 3, accounts only for powers of primes dividing $q$. It is zero at $q=1$ and $O_{q,W,\eta}(1/\log n)$ in general. Dropping it gives an $o(1)$ error. Here $\varphi(1)=1$. The smooth cutoff $\eta$ is fixed independently of $n$.

## 1. Mellin expansion with a summable remainder

Choose $\eta\in C_c^\infty(\mathbb R)$ equal to one on a neighborhood of zero. For $x>0$ let

$$
g_n(x)=\frac{(x/n)^{-1/2}}{\log n}\,
\eta(\log(x/n))\,K\!\left(\frac{\log(x/n)}{h}\right),
\qquad G_n(s)=\int_0^\infty g_n(x)x^{s-1}\,dx.
$$

This $g_n$ is smooth and supported in $[cn,Cn]$ for constants $0<c<1<C$. Its Mellin transform is entire. For $s=\sigma+it$, substitution of $x=n e^{hy}$ gives

$$
G_n(s)=\frac{h n^s}{\log n}\int_{\mathbb R} K(y)
\eta(hy)e^{(\sigma-1/2)hy}e^{ihty}\,dy.
$$

For $-1/2\le\sigma\le 2$ set $a=\sigma-1/2$ and $R_a(u)=\eta(u)e^{au}-1-au$. Uniformly over this interval,

$$
|R_a(u)|\ll |u|^2,\qquad |R_a'(u)|\ll|u|,\qquad
|R_a^{(j)}(u)|\ll_j1\quad(j\ge2).
$$

Near zero this follows from Taylor's theorem. Away from zero use the compact support of $\eta$. For smooth $W$, the function $K$ is Schwartz. The $L^1$ norms of $K(y)R_a(hy)$ and of every fixed derivative are $O(h^2)$ for $h\le1$. Each derivative falling on $R_a(hy)$ supplies a factor of $h$. Integration by parts therefore gives, for every fixed positive integer $A$,

$$
G_n(s)=\frac{h n^s}{\log n}
\left[W(ht)-iha W'(ht)+O_A\!\left(h^2(1+h|t|)^{-A}\right)\right].
$$

The sign follows from $\int yK(y)e^{ivy}dy=W'(v)/i$. In particular, since $W'(0)=0$,

$$
G_n(1)=\frac{q}{\log n}\big[W(0)+O(h^2)\big].
$$

The same integration by parts before expansion gives $|G_n(s)|\ll_A h n^\sigma(1+h|t|)^{-A}/\log n$ on this strip.

## 2. The explicit formula for a primitive character

Write $L(s)=L(s,\chi^*)$ and set $\delta=1$ for conductor one and $\delta=0$ otherwise. By Mellin inversion and absolute convergence of the logarithmic derivative on the initial line,

$$
\sum_{m\ge1}\Lambda(m)\chi^*(m)g_n(m)
=\frac{1}{2\pi i}\int_{\Re s=2} -\frac{L'}{L}(s)G_n(s)\,ds.
$$

Here are details justifying the contour shift. The completed primitive function, with the poles for conductor one removed, is entire of order one and has precisely the nontrivial zeros. Its Hadamard product, differentiated at $2+it$ and taken in real part, gives

$$
\sum_\rho \frac{1}{1+(t-\gamma)^2}\ll_q\log(2+|t|).
$$

Indeed, the zero terms have real parts $(2-\beta)/((2-\beta)^2+(t-\gamma)^2)$, each at least a fixed positive multiple of the summand above. The real contributions from $1/\rho$ in the product are absolutely summable by order one and $0<\beta<1$. On the other side the Dirichlet series at real part 2 is bounded and the gamma logarithmic derivative contributes $O_q(\log(2+|t|))$.

Consequently each unit interval at height $t$ contains $O_q(\log(2+|t|))$ ordinates. For large $|t|$, subtracting the logarithmic derivative of the completed function at $2+it$ from its value at $\sigma+it$ gives the usual local expression

$$
\frac{L'}{L}(\sigma+it)
=\sum_{|\gamma-t|\le1}\frac{1}{\sigma+it-\rho}
+O_q(\log(2+|t|))
$$

away from zeros, uniformly for $-1/2\le\sigma\le2$. The distant differences are bounded by a constant times $(t-\gamma)^{-2}$. Taking the horizontal sides in successive unit intervals at distance at least $c_q/\log(2+|t|)$ from all ordinates is possible by the local count with $c_q$ sufficiently small. There the logarithmic derivative is $O_q(\log^2(2+|t|))$. The rapid decrease of $G_n$ for fixed $n$ makes the horizontal integrals tend to zero.

Move the line to $-1/2$. The pole at 1 contributes $\delta G_n(1)$, and each nontrivial zero contributes $-G_n(\rho)$ per unit of multiplicity. A nonprincipal even primitive character also has a simple trivial zero at 0. Its contribution is $-G_n(0)=O(h/\log n)$. There are no other poles between the lines. On the new line the functional equation and the absolutely convergent logarithmic derivative at real part $3/2$ give $|L'/L|\ll_q\log(2+|t|)$. The integral over that line is

$$
\ll_q \frac{h n^{-1/2}}{\log n}
\int_{\mathbb R}\frac{\log(2+|t|)}{(1+h|t|)^2}\,dt
\ll_q n^{-1/2}.
$$

The local zero count also implies $\sum_\rho(1+h|\gamma|)^{-2}\ll_q h^{-1}\log(2/h)$. Thus the total error from substituting the expansion for $G_n(\rho)$, including all zeros outside the band, is at most

$$
\ll_q \frac{h^3 n}{\log n}
\sum_\rho(1+h|\gamma|)^{-2}\ll_q nh^2=O_q(n^{-1}).
$$

This step only needs $\beta\le1$. It explains why the first derivative term was retained. We have proved

$$
\sum_{m\ge1}\Lambda(m)\chi^*(m)g_n(m)
=\frac{\delta q W(0)-h Z_\chi(n)}{\log n}+O_{q,W,\eta}(n^{-1/2}).
$$

## 3. Character averaging and removal of the spatial cutoff

Define the exact correction for the inducing characters by

$$
E_q(n)=\frac{1}{\varphi(q)}
\sum_{\chi\bmod q}\overline{\chi(n)}
\sum_{\substack{p\mid q\\p\ {\rm prime}}}
\sum_{k\ge1}(\log p)\,\chi^*(p^k)g_n(p^k).
$$

The only nonzero von Mangoldt terms on which $\chi^*$ can differ from $\chi$ are the powers displayed here. For each fixed $p\mid q$ the interval $[cn,Cn]$ includes at most $1+\log(C/c)/\log p$ such powers. On this interval $g_n=O(1/\log n)$, giving the claimed bound. After subtracting $E_q(n)$, character orthogonality selects exactly the terms with $m\equiv n\bmod q$. The remaining pole term comes only from the principal character.

It remains to replace the logarithmic coordinate by the local integer coordinate. Put $m=n+qj$, so that $m/n=1+hj$. On $|hj|\le\epsilon$ with $\epsilon>0$ sufficiently small, $\eta=1$ and

$$
\frac{\log(1+hj)}h=j+O(hj^2),\qquad
\frac{\log m}{\log n}(1+hj)^{-1/2}=1+O(h|j|).
$$

The two arguments of $K$ have the same sign and comparable magnitude. Using $|b_m|\le1$ and the mean value theorem, the error on this range is at most a constant times

$$
h\sum_{j\in\mathbb Z} (|j|+j^2)(1+|j|)^{-4}=O(h).
$$

For $|hj|>\epsilon$, the target tail is $O(h^3)$ by the fourth-power decay of $K$. The original sum has $O(1/h)$ remaining terms on the support of $\eta$, with $|\log(m/n)|$ bounded below and the other weights bounded. These terms also total $O(h^3)$. This proves the stated formula.

## 4. Which spectra and windows this covers

**Positive heights.** If all nontrivial zeros in the band for the inducing characters are on the critical line, the derivative term vanishes. Pairing a negative ordinate for $\chi^*$ with the positive one for its conjugate gives the following expression for the pole and zero terms together, up to $O_q(n^{-1/2}/\log n)$ from any fixed central zeros.

$$
\frac{q}{\varphi(q)\log n}
\left[
W(0)-\frac{2}{\sqrt n}\sum_{\chi\bmod q}
\sum_{\gamma>0} W(h\gamma)\,
\Re\!\left(\overline{\chi(n)}e^{i\gamma\log n}\right)
\right].
$$

The positive ordinates in the inner sum are for $L(s,\chi^*)$. Conjugate channels must both be included. A finite numerical scan supplies no proof of completeness. Using the critical-line specialization over arbitrarily growing bands requires the corresponding Riemann hypotheses or separate control of the omitted contributions.

**Smoothness.** Only two integrations by parts in the Taylor remainder and fourth-power decay of $K,K',K''$ were needed. These properties hold when $W$ has fixed compact support, is $C^2$ on the real line, and has piecewise smooth third derivative of bounded variation. Indeed the fourth distributional derivative of each $v^j W(v)$ for $j=0,1,2$ is a finite measure. This yields the required Fourier decay. The estimates hold uniformly for a family with common compact support and uniform bounds on these norms and the corresponding $L^1$ norms. The restriction $\Omega<\pi$ is useful for interpreting discrete Fourier coefficients. The argument above also applies to support in $[-\pi,\pi]$.

This includes a fixed even trigonometric polynomial multiplied by a quintic smoothstep taper of fixed positive width, provided the cutoff edge is at least that width and at most $\pi$. The smoothstep $10u^3-15u^4+6u^5$ joins its constant extensions with two continuous derivatives. If the edge shrinks below the width, smoothness of the even extension at zero must be checked again. A fixed upper height while $n$ grows without bound does not generally supply the required band or uniform taper.

The lemma is asymptotic. It gives neither a numerical rounding guarantee for a particular $n$ nor a prime-only interpretation. Higher prime powers have weight $1/a$ and require explicit treatment in a prime-counting application.

## Background

- [NIST DLMF §2.5](https://dlmf.nist.gov/2.5) gives the Mellin transform and inversion convention.
- [NIST DLMF §27.8](https://dlmf.nist.gov/27.8) covers characters, induction and orthogonality.
- [NIST DLMF §25.15](https://dlmf.nist.gov/25.15) and [§25.4](https://dlmf.nist.gov/25.4) cover primitive functional equations and the conductor-one case.
- [Davenport, *Multiplicative Number Theory*](https://link.springer.com/book/9780387950976) develops the completed functions, order-one products, zero counts and explicit formulas used here.

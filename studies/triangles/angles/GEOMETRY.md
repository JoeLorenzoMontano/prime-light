# Short angular steps in the split-prime sequence

[Experiment](README.md) · [Source of the coordinates](../trace/README.md) · [Lean checks](../lean/LatticeShells.lean)

These are research arguments for a particular representation and ordering of primes. They combine lattice geometry with established results. We have not established priority or obtained external peer review.

## 1. The triangular lattice behind the waves

Take the primes $p=1\bmod 6$ in increasing order. The [trace calculation](../trace/README.md) identifies a unique $P=(A,\sqrt3 B)$ with $A,B$ integers, $A=1\bmod3$, $B>0$, $|P|^2=p$, and wave score $2A$. Write $\theta_p=\arg P$ in $(0,\pi)$. For a larger such prime $q$ let $Q=(C,\sqrt3 D)$. For now they need not be successive.

Both $A+B$ and $C+D$ are odd. Write $C-A=3u$, $D-B=v$. Then $u,v$ have the same parity. Consequently

$$
|Q-P|^2=12H,\qquad H=\frac{3u^2+v^2}{4}\in\mathbb Z_{\ge1}.
$$

We call $H$ the shell index. It is 0 or 1 modulo 3, so the first two possible squared distances are 12 and 36. For $H=1$ the only displacements in integer coordinates are $(0,\pm2)$ and $(\pm3,\pm1)$. If the prime gap is divisible by 12 the score stays fixed, and if it is 6 modulo 12 the change is $+6$ or $-6$. These statements are checked in Lean. This local geometry also holds for composite norms on this lattice. Primality gives us a unique canonical point.

## 2. What we can rule out before seeing the next angle

The cosine rule separates the change in radius from the turn. Put

$$
t=4p\sin^2\left(\frac{\theta_q-\theta_p}{2}\right),\qquad
R=(\sqrt q-\sqrt p)^2.
$$

Then $t=(12H-R)\sqrt{p/q}$. A proposed next angle gives $t$ using only the current radius and angle. In particular, if $p\ge12{,}000{,}000$ and $0<q-p\le600$, then $R\le600^2/(4p)\le0.0075$ and $1-\sqrt{p/q}\le600/(2p)\le0.000025$. Thus for $H\le48$,

$$
0<12H-t\le 0.0075+576(0.000025)=0.0219<0.03.
$$

For $H\ge49$ the same identity gives $t\ge(588-0.0075)(1-0.000025)>576$. Below 576 only strips $[12H-0.03,12H]$ can occur. Enumerating $|u|\le8,|v|\le14$ of matching parity gives 19 eligible indices up to 48. There is no allowed interval below 9. The gap condition makes this a conditional exclusion. The scoring experiment used a positive fallback density for every possible angle, including cases where the gap might have been larger.

## 3. A shrinking-scale consequence for consecutive split primes

Let $X\le p<q\le2X$ be consecutive **in this subsequence**. For any fixed $A_0,B_0>0$ all but

$$
O_{A_0,B_0}\big(\sqrt X/(\log X)^{A_0}\big)
$$

such pairs satisfy $0<R<(\log X)^{-B_0}$. In particular, on each fixed bounded $t$ range, all but that many pairs have $t$ within $O((\log X)^{-B_0})$ below an allowed $12H$. There is no estimate here for how many pairs actually reach each allowed strip.

**Argument.** Apply [Koukoulopoulos, *Primes in short arithmetic progressions*, Theorem 1.2](https://arxiv.org/pdf/1405.6592#page=3) with $h=X^{1/3}$, $\epsilon=1/24$, $Q=3$. Its exponent $\alpha$ is $1/6$, so $Q^2=9\le X^{1/8}$ eventually. For any fixed $L\ge1$, the integral over $y\in[X,2X]$ of the maximum absolute error in the log-weighted prime count modulo 3 over $(y,y+h]$ is $O_L(hX/(\log X)^L)$. In an interval with no prime equal to 1 modulo 3 that error is at least $h/2$. Such starting positions have total length $O_L(X/(\log X)^L)$.

An exception with $R\ge(\log X)^{-B_0}$ requires $q-p\ge2\sqrt X/(\log X)^{B_0/2}$. It supplies at least $\sqrt X/(\log X)^{B_0/2}$ such starting positions, measured in length, for sufficiently large $X$. Use $p\le y<q-h$. Successive gaps give disjoint intervals. Taking $L\ge\max(1,A_0+B_0/2)$ proves the asserted count. On the remaining pairs, $1-\sqrt{p/q}\le\sqrt{R/X}$ and $12H=R+t\sqrt{q/p}$ is bounded on a bounded $t$ range. This proves the strip statement.

For any fixed $0<c<12$, the number with $t<c$ is therefore $O_{A_0,c}(\sqrt X/(\log X)^{A_0})$ for every $A_0>0$. In contrast, independent uniform angles on the same prime radii would give expected count of order $\sqrt X/\log X$. Indeed each event has probability of order $1/\sqrt X$, and the prime number theorem in progressions gives order $X/\log X$ eligible pairs. This separates these models at **shrinking angular scales**. It neither rules out a product limit in fixed sectors nor provides a computable threshold for the asymptotic estimate.

## 4. Detecting a shortest step from the prime gap

Put $g=(q-p)/6$. Expansion gives $g=Au+Bv+2H$. For any pair with $H=1$,

$$
4p-3(g-2)^2=(Av-3Bu)^2 .
$$

For distinct split primes the converse also holds. Given a square on the left, set $y=g-2$ and let $s$ be its nonnegative square root.

* If $g$ is even, $s$ is even. Choose $A=\pm s/2$ with $A=1\bmod3$ and take $B=y/2$. The case $g=2$ would force $p$ to be a square. Then $B>0$, $C=A$ and $D=B+2$ work.
* If $g$ is odd, let $s'$ be the sign of $s$ giving $s'=1\bmod3$. Choose $u=\pm1$ so $uy=s'\bmod4$. Put $A=(3uy+s')/4$, $B=v(y-us')/4$ with $v=\pm1$ making $B>0$. The numerators are divisible by four, $A=1\bmod3$, and $B=0$ would imply $p$ a square. Set $C=A+3u,D=B+v$. Then $D\ge0$ and equality would make $q$ a square.

Substitution gives both norms, and uniqueness of the prime representations identifies these as the actual points. This gives a way to check shell membership using a separate sieve and integer operations. Both prime labels are already known.

Another form explains why the shell is so rare. The absolute projections $|Au+Bv|$ for the six shortest steps take three values $2B,|A-B|,|A+B|$. In increasing order they are $m,n,m+n$ with $0<m<n$ and $p=m^2+mn+n^2$ by expansion. Zero or a tie would give a square or three times a square. In particular $n>\sqrt{p/3}$. When $g<2+\sqrt{p/3}$, the shortest step is equivalent to $|g-2|=m$. Necessity follows from the projections. For sufficiency pick the corresponding signed step. If $B+v<0$ then $B=1,v=-2$ and $g=0$, impossible. Equality makes $q$ a square. The step lands on the unique admissible point for $q$. The experiment checks both directions on the prime sample. Only necessity is guaranteed for a chosen representation of a composite.

## 5. Why the next gap can grow by exactly 24

Suppose $p<q<r$ are split primes and both steps have squared length 12. Suppose both gaps are at most $6G$ with $G\ge3$, and $q>3G^2+4$. Set $W=Q-P$, $W'=R_1-Q$ for the third point $R_1$, and $g'=(r-q)/6$. The two projections of $Q$ satisfy

$$
a=Q\cdot W/3=g+2,\qquad b=Q\cdot W'/3=g'-2 .
$$

If the directions differ up to sign, then $W\cdot W'=\pm6$ by the six-vector list. Inverting their two-by-two Gram matrix gives $q=a^2+b^2\mp ab$. This is at most $(G+2)^2+(G-2)^2+(G+2)(G-2)=3G^2+4$, a contradiction. The reversal $W'=-W$ returns to $p$, so $W'=W$. Therefore

$$
r-2q+p=2|W|^2=24 .
$$

A straight run of such steps consists of values $(A+3ku)^2+3(B+kv)^2$. It has **at most six prime points above 7**. Indeed modulo 7 the value factors as the product of $A+3ku\pm2(B+kv)$. The product of their slopes is 12 modulo 7 and thus nonzero. Seven consecutive indices contain a root of a linear factor. Six prime values are possible without requiring consecutiveness, for instance $A=-206,B=195,u=-1,v=-1$, $k=0,\ldots,5$. Other split primes occur between those values. This example does not establish a run of six successive split primes.

The formula requires a second shortest step. It is an exact conditional identity, and its value as an unconditional forecast must be measured separately. In particular the proof says nothing about whether the candidate is prime or whether an earlier prime intervenes.

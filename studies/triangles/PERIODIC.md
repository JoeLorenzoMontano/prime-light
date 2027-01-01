# The 81-mode phase pattern

**Research result for this detector.** Take a prime square $m=p^2$ and the *centered*, unit-amplitude four-wave model in [PHASE.md](PHASE.md). How small a disturbance can make its coefficient magnitude drop to $m+1$? For a fixed period that is a power of three, with the reflection symmetry specified below, there is a sharp asymptotic answer. The scale is radians per mode.

$$
\epsilon_{\mathrm{first}}\sqrt{p}\ \longrightarrow\
\sqrt{118098/567176}=0.456312482063\ldots
$$

This is the earliest failure within that family for any fixed period $3^\ell$ with $\ell\ge4$. A pattern of period 81 attains the limit. Shorter powers of three cannot do better. We prove a finite variance inequality for **all** powers of three, then apply a published equidistribution theorem with the period held fixed as $p$ increases. The [extension to arbitrary fixed periods](periods/UNIVERSAL.md) removes the symmetry assumption and gives a bound within 0.4% of this pattern. Growing periods and unrestricted phase errors remain open. The [finite range bounds](RANGE.md) answer a separate question without a periodicity assumption.

This is a mathematical argument with a small exact computer certificate. It has not undergone peer review or a comprehensive priority check. It describes a failure mode of an instrument. It does not predict where the primes occur.

## 1. The rule and its test

Let $d_k=4m-(2k+1)^2$. Give mode $k$ phase $+\epsilon$ if at least one of these conditions holds, and $-\epsilon$ otherwise.

* $d_k\equiv 1\pmod3$
* $d_k\equiv 18\pmod{27}$
* $d_k\equiv0\pmod{81}$

For $p>3$ the first condition alone gives the three-mode pattern. Adding the second gives a period of 27. The third completes the period-81 rule. We picked the conditions by inspecting the fitted sign masks at $p=509,997$. The final rule differs from them at 6 and 12 modes respectively. The sign depends on the target $m$, so this test permits a different perturbation at each target.

We then froze these conditions and tested **all 135 primes between 1,000 and 2,000**, targeting their squares. The period-81 pattern caused an earlier failure than the period-27 and period-three patterns in every case. These are exploratory tests on deliberately selected composites. Each tuple count uses integer arithmetic. The angles come from a numerical root search.

| Period | Smallest scaled angle | Median | Largest | Predicted limit |
|---:|---:|---:|---:|---:|
| 3 | 0.499692 | 0.499829 | 0.500167 | 0.500000 |
| 27 | 0.461248 | 0.461573 | 0.462206 | 0.461690 |
| 81 | 0.455798 | 0.456195 | 0.456694 | 0.456312 |

Run `python -B periodic.py --check` to reproduce [the data](periodic.csv), and `python -B residue_certificate.py` for the finite parts of the proof. The latter uses only Python integers and fractions. $N_j$ counts tuples with $j$ positive phases.

## 2. Variance controls first failure

Write $M=3^\ell$, $\ell\ge1$. Allowed real phase offsets are $\epsilon f((2k+1)\bmod M)$, with $|f|\le1$ and $f(-x)=f(x)$. This means a period of $M$ in $k$ and equal phases at $k$ and $-1-k$ modulo $M$. We permit the choice of $f$ to depend on the target. Let $A=p^2+p+1$. Choose uniformly among the $A$ ordered quadruples of triangular modes contributing to the bin $(p^2-1)/2$, and sum the four values of $f$ to get $Y$. The magnitude of their coherent sum is $A|\mathbb E e^{i\epsilon Y}|$.

With $Y'$ an independent copy, the squared normalized magnitude is

$$
\mathbb E\cos(\epsilon(Y-Y'))=1-\epsilon^2\operatorname{Var}Y+O(\epsilon^4).
$$

The error is uniform because $|Y-Y'|\le8$. This function decreases strictly for $0<\epsilon<\pi/8$ if the variance is positive. The squared cutoff is $(1-p/A)^2=1-2/p+O(p^{-2})$. Thus for a positive limiting variance $V$ the first crossing has $\epsilon\sqrt p\to\sqrt{2/V}$. A uniform upper bound $V+o(1)$ on variance gives a lower bound $\sqrt{2/V}-o(1)$ on the scaled crossing time, by the same expansion. Constant patterns may never cross.

## 3. From odd squares to uniform residues

A contributing tuple corresponds to positive odd integers $x_i=2k_i+1$ with $\sum x_i^2=4p^2$. Independent sign changes preserve the phase rule. We may average over signed odd solutions.

Use the symmetric Hadamard matrix $H$ with rows $(++++),(++--),(+-+-),(+--+)$, where the symbols denote 1 and −1. Then $H^2=4I$. For every integer vector $y$ with $|y|^2=p^2$, $x=Hy$ is odd in every coordinate and $\sum x_i$ is divisible by four. Conversely, for such an $x$, $Hx/4$ is integral since each noninitial row changes the sum by twice the sum of two odd numbers. This is a bijection onto those signed solutions with sum divisible by four. Flipping just the first sign pairs these solutions with the remaining signed solutions and leaves $Y$ unchanged.

We invoke [Ran Xiong, *Equidistribution of Four-Square Representations Under Congruence Restrictions*, Theorem 1(2)](https://doi.org/10.3390/sym18122115). Here the represented integer $p^2$ is odd, $M$ is fixed and odd, and the residue $p^2\bmod M$ is a unit for $p>3$. There are finitely many such residues for each fixed $M$. Hence the vectors $y$ become uniformly distributed on the admissible residue vectors, with error $o(1)$ uniform over the finitely many classes. Modulo $M$, $H$ is invertible. Applying $H$ and dividing by the unit $p$ sends these classes bijectively onto

$$
\mathcal S_M=\{X\bmod M:\ \textstyle\sum X_i^2=4\bmod M\}.
$$

Multiplication by $p$ can be absorbed into $f$, preserving its bound and symmetry. In our displayed rule, the residue tests on $d_k$ are unchanged by a factor $p^2$, since $p^2\equiv1\bmod3$. Thus after rescaling, $d_k$ becomes $4-X_i^2$. The approximation of variance is uniform over all the allowed $f$ for fixed $M$, since the moments are bounded sums over finitely many classes.

For the three specific sign patterns, convolution of four lists of residues gives these exact histograms on $\mathcal S_M$ and variances of $Y=2j-4$.

| $M$ | $j=0$ | $1$ | $2$ | $3$ | $4$ | Variance |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 16 | 0 | 0 | 8 | 0 | 8 |
| 27 | 7,280 | 3,648 | 672 | 3,304 | 2,592 | 760/81 |
| 81 | 165,680 | 115,968 | 29,184 | 70,192 | 91,368 | 567176/59049 |

## 4. The finite extremum

We now maximize variance on $\mathcal S_M$. Even the larger class of all real functions on residues with $|f|\le1$ satisfies our bound in this finite problem. The reflection assumption in Section 3 is needed to transfer the result to positive triangular indices.

Each solution mod 3 has a nonzero coordinate, so each lifts in exactly $3^3$ ways to the next power. There are 24 solutions mod 3. Hence $|\mathcal S_M|=8M^3/9$, and lifting a function from a smaller power does not change its variance. It suffices to treat $M\ge81$.

Use the *uniform* inner product $\langle f,g\rangle=M^{-1}\sum_x f(x)g(x)$ on residues. Kernels act by averaging over their second coordinate. Let

$$
\rho(x,y)=\frac{9}{8M}\#\{(a,b)\bmod M:a^2+b^2=4-x^2-y^2\bmod M\},
\qquad d(x)=\mathbb E_y\rho(x,y).
$$

These are the two- and one-coordinate densities relative to uniform measure. Write $K=12\rho-16d\otimes d$, with $(u\otimes u)f=u\langle u,f\rangle$. The variance equals

$$
4\langle d,f^2\rangle+\langle f,Kf\rangle.
$$

Let $v$ be the period-81 sign pattern above, using $4-x^2$. Define $D=v(Kv)$ pointwise, $L=\operatorname{diag}(D)-K$. Then $Lv=0$. We show $L$ is positive semidefinite with kernel precisely the span of $v$, and $D>0$. It follows that the variance is at most $\langle 4d+D,1\rangle$, attained by $v$ and $-v$ alone. This is the value from the 81 row of the table.

## 5. Controlling every lift of the 81 classes

Subscript 0 denotes the quantities computed mod 81 and pulled back to $M$. Write $\delta=d-d_0$ and $\Delta=\rho-\rho_0$. Use the disjoint sets

$$
B=\{x:3\mid x\},\quad S=\{x:x\equiv\pm2\bmod81\},\quad T=\{x:4-x^2\equiv9\bmod27\}.
$$

**Pair density.** For $a^2+b^2=r$ modulo $3^j$, the count divided by $3^j$ is at most $4/3$. For unit $r$ there are four solutions modulo 3, each lifting three ways per level. When $3\mid r$ both variables must be multiples of 3. For $j\ge2$ this gives zero unless $9\mid r$, in which case the normalized count reduces to the one at $j-2$ and target $r/9$. The initial normalized values for the zero target at levels 0 and 1 are $1$ and $1/3$. Thus $\Delta$ vanishes unless $x^2+y^2=4\bmod81$, and there $|\Delta|\le9/8$.

Every such edge joins $B$ to $S$ or $T$. At fixed $x$ in $B,S,T$ the numbers of neighbors modulo 81 are respectively 2, 9, 6. For $B$ the two unit roots exist by lifting the roots mod 3. For $S$ the neighbor is a multiple of 9. For $T$ divide the neighbor square by 9 and solve a unit square equation mod 9. The signed edge bound $2|ab|\le3a^2+b^2/3$ with $a$ at the $B$ endpoint therefore yields

$$
12|\langle f,\Delta f\rangle|
\le\langle 1_B+\tfrac12 1_S+\tfrac13 1_T,f^2\rangle.
$$

**Single-coordinate density.** Let $g_j(r)$ count triples of squares summing to $r$ modulo $3^j$, divided by $3^{2j}$. For unit $r$ the value is $2/3$ or $4/3$ by counting mod 3 and lifting. For $3\mid r$ the solutions with a unit coordinate contribute $8/9$ from the eight nonzero triples mod 3 with all entries units. For $j\ge2$ the other solutions contribute $\tfrac13g_{j-2}(r/9)$ if $9\mid r$, and zero otherwise. With $g_0=1$, $g_1(0)=1$, these values lie in $[2/3,4/3]$. Since $d(x)=(9/8)g_\ell(4-x^2)$, only $S$ can change after level 4. Two recursions give $|\delta|\le(9/8)(1/9)(1/3)=1/24$ there.

On edges out of a unit, $v(y)=1$ on the other side. For fixed $x\in B$ the two possible neighbor classes are opposite residues and have the same $v$ value, while $\delta(x)=0$. Hence $\Delta v=\delta$. The histogram gives $\langle d,v\rangle=\langle d_0,v\rangle=-50/243$. We get

$$
|D-D_0|\le(12+16\cdot50/243)|\delta|\le0.64\,1_S.
$$

Finally put $a=\langle d_0,f\rangle$, $b=\langle\delta,f\rangle$. The change in the rank-one contribution to $\langle f,Lf\rangle$ is $32ab+16b^2$. This is bounded below by $-a^2/10-2560b^2$. Cauchy–Schwarz gives $2560b^2\le2560(2/81)(1/24)^2\langle 1_S,f^2\rangle\le0.11\langle1_S,f^2\rangle$.

## 6. A single exact matrix check

Combining all losses, with $e=1_B+(5/4)1_S+(1/3)1_T$, gives the quadratic form inequality

$$
L+20v\otimes v\ \succeq\
\operatorname{diag}(D_0-e)-K_0+20v\otimes v-\tfrac1{10}d_0\otimes d_0.
$$

The right side is positive definite. On functions of the 81 residue classes, [residue_certificate.py](residue_certificate.py) constructs its symmetric matrix (kernel entries divided by 81). Multiplying by 466560 clears denominators. All 81 leading principal minors are positive by exact fraction-free elimination, so Sylvester's criterion applies. On functions of mean zero inside each residue class, the kernels vanish and the remaining diagonal has minimum $40/729$. The two subspaces are orthogonal and invariant. This also shows $D>0$ using the preceding diagonal bound.

For any $f$ perpendicular to $v$ the extra rank-one term on the left vanishes. Since $Lv=0$, this proves the claimed positivity and kernel of $L$, completing the optimality proof.

The value 20 in the matrix test is a convenient certificate parameter. The arithmetic identity, four-square equidistribution theorem and general positive-definite matrix tools are established mathematics. The particular phase pattern, extremal argument, and detector interpretation are candidates for further independent review.

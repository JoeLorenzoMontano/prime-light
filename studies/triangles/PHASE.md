# How small a phase error can fool the four-wave readout?

We analyze the centered detector with a magnitude cutoff. The calculation assumes unit-amplitude modes and exact extraction of one complex coefficient. No physical measurement is claimed. The underlying four-triangular-number and theta identities are classical. The derivation below makes no priority claim.

## Model and guarantee

Let $T_k=k(k+1)/2$ for $k\ge0$. For an odd $m=2n+1\ge3$, write

$$
C_m=[q^n]\left(\sum_{T_k\le n} e^{i(\alpha+\beta T_k+\delta_k)}q^{T_k}\right)^4.
$$

Each ordered quadruple of modes summing to $n$ contributes once. In the absence of residual errors $\delta_k$, their number is $A=\sigma(m)$ by the four-triangular-number identity, where $\sigma$ sums the positive divisors. The common factor $e^{i(4\alpha+\beta n)}$ disappears on taking the magnitude. This explains why a global phase and a shift of the time origin cost nothing here.

**Decision rule.** Report prime when $|C_m|\le m+1$. For a prime, the triangle inequality gives that upper bound for every phase choice. For a composite, $A\ge m+1+\sqrt m$. A nonsquare composite has a pair of proper divisors with product $m$, and a square has $\sqrt m$.

If every residual phase satisfies $|\delta_k|\le\epsilon\le\pi/8$, projection onto the common axis gives

$$
A\cos(4\epsilon)\le |C_m|\le A.
$$

Consequently every odd candidate through $X$ is correctly classified if

$$
\epsilon < \tfrac14\arccos\left(\frac{X+1}{X+1+\sqrt X}\right)
\sim \frac{1}{\sqrt8\,X^{1/4}}\quad\text{radians}.
$$

The fraction inside arccos increases for $X\ge1$. This is a sufficient bound. The next calculation asks how close an explicit error can come to it.

## A periodic error with a calculable failure point

Set $m=p^2$ for a prime $p>3$. Give mode $k$ a residual phase $+\epsilon$ when $k\equiv1\pmod3$, and $-\epsilon$ otherwise. This is a repeating three-mode pattern. The positive sign occurs exactly when $T_k\equiv1\pmod3$. All other $T_k$ are multiples of three.

Since $3\mid n$, only zero or three positive signs can occur among the four modes in a contributing tuple. Let their ordered counts be $N_0$ and $N_3$. Then $A=N_0+N_3=p^2+p+1$, and, up to the common phase,

$$
C_m=N_0 e^{-4i\epsilon}+N_3 e^{2i\epsilon},
\qquad
|C_m|^2=A^2-4N_0N_3\sin^2(3\epsilon).
$$

The first crossing of the prime threshold $B=p^2+1$ is therefore

$$
\epsilon_*=\tfrac13\arcsin\sqrt{\frac{A^2-B^2}{4N_0N_3}},
$$

when the argument is at most one. The counts below imply

$$
N_3=\frac{(p+1)^2}{3}\quad (p\equiv5\bmod6),
\qquad
N_3=\frac A3+O(p)\quad(\text{all primes }p>3).
$$

As $p$ grows, $A^2-B^2\sim2p^3$ and $4N_0N_3\sim8p^4/9$, hence $\epsilon_*\sim1/(2\sqrt p)$ radians. Along $X=p^2$, the guaranteed radius and this explicit failure angle have the **same power of $X$**, with limiting ratio $\sqrt2$. The argument gives no claim that this pattern is the worst possible. For arbitrary sufficiently large $X$, Bertrand's postulate gives a prime between $\lfloor\sqrt X/2\rfloor$ and twice that integer, so the worst-case radius through $X$ is $\Theta(X^{-1/4})$ as well.

## A four-dimensional reflection gives the counts

The following argument works for any $m=6r+1>0$, with $n=3r$. Use Euler's pentagonal theorem and Jacobi's cubic identity, with $E(x)=\prod_{\ell\ge1}(1-x^\ell)$.

$$
E(x)=\sum_{j\in\mathbb Z}(-1)^j x^{j(3j+1)/2},
\qquad
E(x)^3=\sum_{k\ge0}(-1)^k(2k+1)x^{T_k}.
$$

**Claim.** $N_0-2N_3=[x^r]E(x)^4$.

To see it, replace each $T_k$ by the positive odd coordinate $2k+1$. The four squares then sum to $4m$. In an $N_0$ tuple none is divisible by three, so each has a unique sign choice $x_i=6j_i+1$. Since $(6j_i+1)^2=24j_i(3j_i+1)/2+1$, the coefficient of $E^4$ counts exactly those tuples with weight $(-1)^{\sum j_i}$. It remains to show that the number of negative weights is $N_3$.

Apply the norm-preserving involution

$$
y=\tfrac12
\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix}x.
$$

When $\sum j_i$ is odd, all $y_i$ are odd. Also $y_1\equiv-1\pmod6$ and $y_2,y_3,y_4$ are odd multiples of three. For each ordered list of absolute values with this exceptional coordinate first, the sign of $y_1$ is forced. Exactly four of the eight remaining sign choices give $\sum y_i\equiv2\pmod4$, since changing any one sign toggles the condition. This is precisely the condition that the inverse transform give four odd integers. Those integers are 1 modulo three and thus 1 modulo six. Oddness of $y_1$ forces $\sum j_i$ odd. The four sign choices match the four positions of the exceptional coordinate counted in $N_3$. This proves the claim.

## An elementary evaluation at prime squares

Multiplying the two classical series instead gives the same coefficient as a short weighted sum

$$
a=N_0-2N_3=
\sum_{\substack{j\in\mathbb Z,\ k\ge0\\(6j+1)^2+3(2k+1)^2=4p^2}}
(-1)^{j+k}(2k+1).
$$

Write $u=6j+1$ and $v=2k+1$. If $p\equiv5\pmod6$, then $-3$ is not a square modulo $p$. A square root would give a nontrivial cube root of unity via $(-1+\sqrt{-3})/2$, impossible since $3\nmid p-1$. Thus $p$ divides both coordinates. The only admissible point is $(u,v)=(-p,p)$, since after division the equation becomes $U^2+3V^2=4$ with $V>0$ odd. Here $j+k=(p-2)/3$ is odd, hence $a=-p$ and $N_3=(A+p)/3$.

For either residue class of $p>3$, the points with $p\mid v$ contribute at most one term. All remaining points have $u/v$ modulo $p^2$ among at most two roots of $z^2=-3$. Indeed, roots modulo $p$ are nonzero, and two lifts of the same root must agree modulo $p^2$ by factoring their difference of squares. In each root class, fix one point $(u_0,v_0)$. Then $u_0v-v_0u$ is a multiple of $p^2$, with absolute value at most $4p^2/\sqrt3$ by the area bound for vectors $(u,\sqrt3 v)$ of length $2p$. This gives at most five parallel lines, each meeting the ellipse at most twice. There are at most 21 points in total, each weighted by at most $2p/\sqrt3$. Thus $a=O(p)$ and $N_3=(A-a)/3=A/3+O(p)$.

## Exact checks

Run Python 3.9 or newer on **phase_check.py**. The script enumerates ordered pairs and matches complementary sums, checks the reflection identity for $m=1,7,\ldots,3001$, then checks eight square examples. To certify a misclassification with $\tan\epsilon=1/t$, the sign of $|C_m|^2-B^2$ equals the sign of the integer

$$
(A^2-B^2)(t^2+1)^3 -4N_0N_3(3t^2-1)^2.
$$

| $p$ | $m$ | Guaranteed below | Pattern crosses at | $t$ | Measured magnitude | Prime threshold |
|---:|---:|---:|---:|---:|---:|---:|
| 101 | 10,201 | 2.0073° | 2.8330° | 20 | 10,199.898 | 10,202 |
| 509 | 259,081 | 0.8971° | 1.2682° | 45 | 259,078.148 | 259,082 |
| 997 | 994,009 | 0.6413° | 0.9067° | 63 | 994,004.191 | 994,010 |

All displayed magnitudes are computed, with angles in degrees for readability. In each row $t+1$ reverses the sign of the integer certificate. The guarantee excludes gain variation, finite sampling, leakage and readout noise. It concerns this specific magnitude threshold. A detector that uses phase information or several measurements would need its own analysis.

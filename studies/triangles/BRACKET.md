# Bounding the smallest phase error that fools a given square

This supplements **PHASE.md**. The question here is narrower. Fix one composite $m=p^2$. How large can the worst residual phase be before *some* choice of phases hides that composite from the magnitude threshold? Each mode has unit gain and retains its own phase even if it occurs repeatedly in one tuple. Assume exact coefficient extraction.

Let $\epsilon_{\rm fail}$ be the smallest $\max_k|\delta_k|$ for which $|C_m|\le p^2+1$. We obtain **two-sided bounds**, with the displayed angles rounded.

| Candidate | Safe through $L$ | Explicit failure at $U$ | $U/L-1$ | Magnitude at $U$ | Cutoff |
|---:|---:|---:|---:|---:|---:|
| $509^2=259081$ | 1.153821079° | 1.155466156° | < 0.15% | 259081.904622 | 259082 |
| $997^2=994009$ | 0.826402003° | 0.827198940° | < 0.10% | 994009.753412 | 994010 |

For $A=p^2+p+1$, the exact boundaries in radians are

$$
L=\sqrt{\frac{2000p}{A b}},\qquad U=\arctan(50/t),\qquad L<\epsilon_{\rm fail}\le U,
$$

where $(p,b,t)$ is $(509,9670,2479)$ or $(997,9633,3463)$. The bounds concern these individual coefficients. They do not guarantee performance at every smaller index.

## A lower bound for every choice of phases

Pick a uniformly random **ordered** quadruple $(K_1,K_2,K_3,K_4)$ of nonnegative indices with $\sum_j T_{K_j}=(p^2-1)/2$. There are $A$ such tuples and $p$ available modes, numbered from 0 to $p-1$. This probability space just averages a finite sum. It makes no statistical assumption about the errors.

Write $\delta_i=\epsilon s_i$ with $|s_i|\le1$ and $Z=\sum_j s_{K_j}$. Remove the common phase, including the mean of $Z$, then project onto the real axis. By $\cos x\ge1-x^2/2$,

$$
|C_m|=A\left|\mathbb E e^{i\epsilon(Z-\mathbb E Z)}\right|
\ge A\left(1-\tfrac12\epsilon^2\operatorname{Var} Z\right).
$$

Let $W_{ij}$ count the tuples beginning with modes $i,j$, let $d_i=\sum_jW_{ij}$, and set

$$
H=4A\,\operatorname{diag}(d)+12A W-16dd^{\mathsf T}.
$$

Expanding the variance and using the symmetry of the four positions gives $A^2\operatorname{Var} Z=s^{\mathsf T}Hs$. For **any** integer matrix $D$ with $p$ rows and any positive integer $c$, set $R=c^2 H+DD^{\mathsf T}$. Then

$$
c^2 A^2\operatorname{Var} Z
=s^{\mathsf T}Rs-\|D^{\mathsf T}s\|^2
\le \sum_{i,j}|R_{ij}|.
$$

The script finds a useful $D$ for $c=50$ and verifies the strict integer inequality

$$
1000\sum_{i,j}|R_{ij}| < b c^2 A^2.
$$

Thus $\operatorname{Var} Z<b/1000$ for every allowed vector. At $\epsilon\le L$ the projected magnitude strictly exceeds $A-p=p^2+1$, as required.

The search for $D$ uses floating point. It starts with six-component unit vectors as rows of a matrix $X$ and repeatedly normalizes the rows of $HX$. It uses the resulting diagonal multipliers to propose a positive definite matrix close to a diagonal matrix minus $H/A^2$. Its Cholesky factor, scaled and rounded, supplies $D$. Convergence, eigenvalue accuracy and optimality have no role in the proof. The integer check alone certifies the lower bound. A different numerical platform may find a different valid $D$.

## A failure certificate

When $\epsilon\le\pi/16$, at least one minimizing pattern has every phase equal to $+\epsilon$ or $-\epsilon$. Indeed, $|C_m|^2$ is a sum over pairs of tuples of cosines of linear phase differences. All arguments have absolute value at most $8\epsilon\le\pi/2$. Each cosine is concave on that interval. The sum is concave on the box, so its minimum is attained at a vertex. The lower bound above independently covers the entire box.

The script gives an explicit bit mask for each candidate. A 1 in bit position $i$ selects the positive phase on mode $i$, with bit 0 least significant. For each mask, matching complementary sums of two triangular numbers gives the following ordered counts of tuples with $j$ positive phases.

| $p$ | $j=0$ | $j=1$ | $j=2$ | $j=3$ | $j=4$ |
|---:|---:|---:|---:|---:|---:|
| 509 | 85807 | 64788 | 18900 | 36384 | 53712 |
| 997 | 322719 | 254028 | 73368 | 136956 | 207936 |

Calling those counts $N_j$, calculate the Gaussian integer

$$
G=\sum_{j=0}^4 N_j (t+50i)^j(t-50i)^{4-j}.
$$

At $\epsilon=U$, the magnitude is $|G|/(t^2+2500)^2$. The code verifies $|G|^2<(p^2+1)^2(t^2+2500)^4$ exactly. The displayed relative widths are also checked using the rational upper bound $\arctan x<x-x^3/3+x^5/5$ for $x=50/t$.

## Reproducing the calculation

Run **phase_bracket.py** with Python 3.9 or newer and NumPy. The checks use signed 64-bit arrays with overflow bounds, Python integers and rational arithmetic. On one run the certified bounds on $\operatorname{Var}Z$ were $1628879909137240/168468718202500$ and $23840233120984327/2475097325122500$. Changing the search can change these intermediate fractions. Each run independently checks that the resulting bounds suffice.

These certificates describe worst-case phase errors for an ideal coefficient readout. They do not estimate the probability of a misclassification under random noise, demonstrate hardware feasibility or establish a new rule governing primes.

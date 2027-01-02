# A finite error bound for the chance of no hits

**Proof draft.** The estimate below applies to any nonnegative integer count $X$ with a finite second moment. In the [original search](../README.md#definition-and-conjecture), take $X$ to count genuine hits inside the box. The event $X=0$ says the first radius lies outside it. The unknown arithmetic is how often the searches satisfy the input inequalities as the prime scales grow.

The [Lean proof](../../lean/PROGRESS.md) gives a related bound via a truncated exponential, and verifies the shortfall estimate used below for finite lists with rational targets. The generating function and real-valued conclusions on this page are separate mathematical arguments.

## 1. Quantities to measure

Fix the target mean $s>0$. For $j\ge0$ put

$$
 d_j=\mathbb E[X\mathbf1_{\{X>j\}}]-s\Pr(X\ge j),
 \qquad e_j=(-d_j)_+,\qquad F=\mathbb E[X(X-1)].
$$

The first shortfall $e_0$ is the amount by which the actual mean falls below $s$. At positive $j$, compare the total hits in searches with more than $j$ hits to the target times the number of searches with at least $j$ hits. These are exactly the signs in [the replacement criterion](last.md#5-a-one-sided-test-at-a-marked-site-for-the-original-law) after averaging. For $n\ge1$ with $s\le n+2$ define

$$
 Q=(F-s^2)_+,\quad
 H_n=e_0+\frac1s\sum_{j=1}^n e_j+\Pr(X>n),
 \quad A_s=\frac{1-e^{-s}}{s^2}.
$$

Then

$$
 \boxed{-A_s Q-H_n\ \le\ \Pr(X=0)-e^{-s}
          \ \le\ (1/s-A_s)Q+H_n.} \tag{1}
$$

For the whole count distribution we obtain

$$
 d_{\rm TV}(\mathcal L(X),\operatorname{Pois}(s))
    \le \max(1,1/s)\,(Q+2sH_n). \tag{2}
$$

One may replace the last probability in $H_n$ by $F/[n(n+1)]$. Thus one pair upper bound and **only the downward errors** at finitely many thresholds give a numerical error bound with no higher moments. If $Q\to0$ and each fixed $e_j\to0$, take the limit superior with $n$ fixed, then send $n$ to infinity. This would prove convergence in total variation. For the prime search even the limiting mean lower bound $e_0\to0$ at the proposed radius is open.

## 2. Proof

Write $p_j=\Pr(X=j)$. If $j>n$, then $j+1\ge s$, so

$$
 d_j\ge (j+1-s)\Pr(X>j)-s p_j\ge -s p_j.
$$

Summing gives $\sum_{j>n}e_j\le s\Pr(X>n)$. This is the [finite tail lemma](../../lean/Deficit.lean). Also

$$
 s d_0+\sum_{j\ge1}d_j=F-s^2
$$

by summing the two tails. All sums converge absolutely. In the signed list $s d_0,d_1,d_2,\ldots$ the total negative mass is at most $sH_n$ and the total positive mass at most $Q+sH_n$.

Let $G(u)=\mathbb E u^X$. Comparing coefficients gives

$$
 G'(u)-sG(u)=d_0-(1-u)\sum_{j\ge1}d_j u^{j-1}.
$$

Multiply by $e^{-su}$ and integrate from 0 to 1. Since $G(1)=1$,

$$
 p_0-e^{-s}=-A_s(s d_0)+\sum_{j\ge1}w_j d_j,\qquad
 w_j=\int_0^1(1-u)u^{j-1}e^{-su}\,du.
$$

The weights decrease from $w_1=1/s-A_s$ to zero. The smallest coefficient of the signed list is $-A_s$, the largest $1/s-A_s$. Using the two bounds on positive and negative mass gives (1).

For (2), integrate from $z$ to 1 instead and substitute $u=1-v+vz$. Thus

$$
 G(z)-e^{s(z-1)}
 =-\int_0^1 e^{s(1-v)(z-1)}
  \left[(1-z)d_0-v(1-z)^2\sum_{j\ge1}d_j(1-v+vz)^{j-1}\right]\,dv .
$$

The exponential and the binomial powers have nonnegative coefficients summing to one. Multiplication by them cannot increase the sum of absolute coefficients. Half that sum for $1-z$ is one and for $(1-z)^2$ is two. Since $\int_0^1 2v\,dv=1$, total variation is bounded by $|d_0|+\sum_{j\ge1}|d_j|$. Absolute summability justifies integrating coefficient by coefficient. Apply the signed mass bounds to conclude.

## 3. Finite replay

The [checker](../checks/check_empty.py) verifies the integer recurrences exactly and checks the real-valued inequalities numerically in **20,566** small synthetic cases. It then reads the [3,072 archived counts](../third/README.md) at the original two caps. Run with Python 3 from this directory using `python3 ../checks/check_empty.py`. [Output](../checks/check_empty.txt).

As a worked example use $s=9/4$, a round reference near the finite forecast of 6,941 hits over these 3,072 searches. The observed empty fraction was $331/3072=10.775\%$ against $10.540\%$ under this reference. At $n=6$ the pair excess is zero, the mean shortfall is 0.02962, the additional shortfalls cost 0.02539, and the tail costs 0.00846. Equation (1) allows a gap of 6.35 percentage points. The actual gap was 0.235 percentage points. This bound is conservative.

This is an illustration with a chosen reference and caps that vary by band. It uses measured counts, including the one-sided shortfalls, and supplies no independent asymptotic evidence. The [alternative interval approach](flow.md) asks which estimates could be available before the final primality test.

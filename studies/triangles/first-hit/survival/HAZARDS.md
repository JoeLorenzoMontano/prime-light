# How many rows survive when failure rates depend on the other tests?

**Unconditional finite bounds.** The lower estimate uses one-position counts only. The approximation in §2 also uses two-position counts. The application to growing prime shells depends on the indicated analytic estimates. We do not have the rate bound needed for the prime law.

## 1. A finite lower bound with errors in the rates

Use the [ten original norms](../README.md#definition-and-conjecture). A row is a start on one scale. At stage $i$, take all ordered $r$-tuples of distinct surviving rows **on the same scale**, then pool across scales. Use $r=1$ for the mean and $r=2$ for the second factorial moment. Flag each position whose value $v$ has a prime divisor in $(v^{b_i},v^{b_{i+1}}]$. Every earlier test still applies. Repeated positions in different rows count separately.

Write $M_i$ for the number of entering tuples and $F_i,Q_i$ for the sums of $z$ and $\binom z2$ over tuples carrying $z$ flags. Use totals or divide all three quantities by the same number of scales. With $D_i=M_i-M_{i+1}$, counting tuples with at least one flag gives

$$
 0\le D_i\le F_i\le 10rD_i,\qquad F_i-Q_i\le D_i.
$$

Suppose $D_i\le B$ and $d_iF_i\le a_iM_i+e_i$, where $d_i>0$ and the other parameters are nonnegative. Put $p_i=d_i/(d_i+a_i)$ and $P=\prod_i p_i$. Then

$$
 \boxed{\displaystyle M_n\ge (M_0+B)P-B-
 \sum_{i=0}^{n-1}\frac{e_i}{d_i+a_i}\prod_{\ell>i}p_\ell.} \tag{1}
$$

Indeed $d_iD_i\le a_iM_i+e_i\le a_i(M_{i+1}+B)+e_i$. Rearrange for $M_{i+1}+B$ and iterate. The largest single loss can serve as $B$ across all stages. An early error is discounted by all later $p_\ell$.

[HazardFloor.lean](../../lean/HazardFloor.lean) proves the integer version with denominators cleared, including the sum of errors and the specialization to measured flag lists ([axioms](floor.txt)). The lists are linked by their sizes and a loss cap. Lean checks the inequalities, leaving the source of the rates and any asymptotic estimates outside that proof.

For measured $x_i=F_i/M_i$ (zero if empty), use $p_i=1/(1+x_i)$ and $e_i=0$. Taking $B_i=F_i$ separately at each step yields

$$
 M_n\ge M_0P-\sum_i F_i(1-p_i)\prod_{\ell>i}p_\ell. \tag{2}
$$

Apply the one-step argument with $B_i$ and iterate on $M_i$ itself. This improves (1) with $B=\max_i F_i$. Both lower bounds can be clipped at zero.

## 2. Linear error in the mesh width

Let $H=\sum_i x_i$. This is $r$ times the hazard in the [earlier convention](../notes/hazards.md). Since $1-x\le e^{-x}\le 1/(1+x)$ for $x\ge0$, (1) and $M_{i+1}\le M_i(1-x_i)+Q_i$ give

$$
 -B(1-e^{-H})\le M_n-M_0 e^{-H}
 \le\sum_i Q_i\exp\left(-\sum_{\ell>i}x_\ell\right). \tag{3}
$$

No division by the terminal count is needed. For an entirely rational upper bound one may replace the exponential factors on the upper side, including the leading one, by products of $p_i$. This is the upper column of [mesh.txt](mesh.txt).

Fix a starting exponent $a>0$ below $1/2$ and a radius coefficient $t>0$ in $R=\lfloor t(\log S^2)^5\rfloor$. Use per-scale averages. Stop at $1/2-\epsilon$ with maximum interval length $\delta$. Under the [one- and two-mark bounds](../notes/hazards.md#3-why-the-errors-vanish), for each fixed mesh in the large-shell limit we have $F_i\ll_{a,t,r} b_{i+1}-b_i+o(1)$ and $Q_i\ll_{a,t,r}(b_{i+1}-b_i)^2+o(1)$. Thus $\max_i F_i$ and $\sum_i Q_i$ are both $O_{a,t,r}(\delta)+o(1)$. The omitted interval costs $O_{a,t,r}(\epsilon)+o(1)$ by one mark. Consequently

$$
 \limsup_{S\to\infty}|\mathbb E(X)_r-M_0e^{-H}|
 \ll_{a,t,r}\epsilon+\delta,
$$

where $X$ counts genuine rows and $(X)_r$ denotes a falling factorial. This improves the earlier square-root error in $\delta$. The lower direction alone uses just the one-mark bound. The order of limits matters. No estimate uniform in a mesh shrinking with $S$ is asserted.

## 3. A quantitative test for the missing positive mean

Take $r=1$ and a sufficiently early fixed $a$ with $0<c\le M_0\le C$ eventually, as in the [early sieve](../notes/early.md). Use equal meshes with $n$ intervals. For $\tau>0$ put

$$
 H_\tau=\sum_i\frac{F_i}{M_i+\tau},\qquad
 J(\tau)=\limsup_{\epsilon\downarrow0}\limsup_{n\to\infty}
          \limsup_{S\to\infty} H_\tau.
$$

Only preterminal counts occur. Keep the one-mark estimates of §2, including the terminal loss estimate. Then

$$
 \liminf_{S\to\infty}\mathbb E X>0
 \quad\Longleftrightarrow\quad
 \liminf_{\tau\downarrow0}\frac{J(\tau)}{\log(1/\tau)}<1. \tag{4}
$$

For the forward direction, $M_n\ge\mathbb E X$ and $F_i\le10D_i$ give $H_\tau\le10\log((M_0+\tau)/(M_n+\tau))$ by summation. Conversely, apply (1) to $M_i+\tau$ with rates $F_i/(M_i+\tau)$, obtaining

$$
 M_n+\tau+B\ge(M_0+\tau+B)e^{-H_\tau}.
$$

If the genuine mean tends to zero on a subsequence, then along it $M_n\le K\epsilon+o(1)$ and $B\le K\delta+o(1)$ with a fixed $K$. In the stated order this forces $J(\tau)\ge\log((c+\tau)/\tau)$. More quantitatively, any single $\tau$ with $J(\tau)<\log((c+\tau)/\tau)$ gives the positive floor $(c+\tau)e^{-J(\tau)}-\tau$ for the lower limit of the mean.

With two-mark control as well, a zero lower limit forces the ratio in (4) to tend to **one**. Indeed $0\le F_i-D_i\le Q_i$. Integrating $1/(u+\tau)$ from $M_{i+1}$ to $M_i$ and comparing with the right endpoint of that interval gives

$$
 \left|H_\tau-\log\frac{M_0+\tau}{M_n+\tau}\right|
 \le \tau^{-1}\sum_i Q_i+\frac{B M_0}{2\tau^2}.
$$

At fixed $\tau$ both error terms vanish, and the logarithm is at most $\log((C+\tau)/\tau)$. This also illustrates the obstruction. A fictitious population in which each row fails once at a uniform time on the entire interval $[a,1/2]$ has $Q_i=0$, $F_i$ proportional to width and zero terminal mass. The mark estimates alone cannot rule that out. Equation (4) is a criterion, with the required arithmetic improvement still open.

## 4. Dependence and the median

For $r=1,2$ write $H^{(r)}$ for the corresponding $H$. The exponential estimates for the second moment divided by the square of the first differ from the initial ratio by a factor $\exp(2H^{(1)}-H^{(2)})$. This compares survival of a row sampled alone with survival under weighting by the number of other rows on its scale. In a limiting ratio a positive mean floor is essential because (3) controls absolute errors.

For genuine mean $m$ and second factorial moment $f$, [the integer bound](../placement/MOMENTS.md) gives coverage at least $(2jm-f)/(j(j+1))$ for every positive integer $j$. A uniform positive margin in $2jm-f>j(j+1)/2$ at a fixed $t$ would put the median below that radius. Together with the small-radius upper sieve this would yield median order $(\log h)^5$. The stronger conjecture about the full empty fraction needs additional information.

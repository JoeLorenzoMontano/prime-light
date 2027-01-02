# Keeping only survivors while changing the order locally

**Analytic draft.** After any prescribed set of divisor tests has passed, most of the remaining tests give a small additional error measured on the **new, smaller count scale**. We can process every range if we average the step errors and allow changes of order inside short groups of neighboring ranges. The original increasing order and the total accumulated error remain open for these wide intervals. A [separate estimate](fine.md) uses narrow intervals and observed column rates.

## 1. A bound after any prescribed history

Use the [window notation](windows.md#1-statement) and ordinary unweighted counts. For any $A\subseteq\{1,\ldots,m\}$ let

$$
 M_A=M p_A,\qquad F_A=C_A/M_A,\qquad n=m-|A|.
$$

For $j\notin A$ and any nonempty subset $B$ of the $r$ remaining positions, write $X_{A,j,B}$ for the count that survives $A$ at all $r$ positions and window $j$ at the positions of $B$. Put $q_j=d_{w_j}/d_{w_{j-1}}$. Uniformly over **fixed** $A$ we obtain

$$
 \boxed{\sum_{j\notin A}\mathbb E_h
 \left[\left(\frac{X_{A,j,B}-q_j^{|B|}C_A}{M_A}\right)^2\right]\ll1.} \tag{1}
$$

For the full set of positions this implies

$$
 \sum_{j\notin A}\mathbb E_h (F_{A\cup\{j\}}-F_A)^2\ll1, \tag{2}
$$

since $p_j=q_j^r$ stays bounded below. Let $U_{A,j}=C_A\prod_i(X_{A,j,\{i\}}/C_A)$, taken as zero for empty lists. This is the expected count after independently shuffling the $r$ remaining positions within the current $C_A$ rows. Telescoping the product of probabilities and using (1) for the single positions and the full set gives

$$
 \sum_{j\notin A}\mathbb E_h
 \left[\left(\frac{C_{A\cup\{j\}}-U_{A,j}}{M_A}\right)^2\right]\ll1. \tag{3}
$$

All three bounds allow exceptional choices of $j$. The upper constant is uniform over $A$ but we take the expectation over $h$ **after fixing** $A$.

## 2. Why the estimates survive the shrinking count scale

By telescoping the product of all the $p_j$,

$$
 M_{\{1,\ldots,m\}}
 = M(d_{w_m}/d_x)^r
 \asymp (L/\log w_m)^r
 \asymp (\log L)^{2r}.
$$

Choose a fixed $\rho$ with $2^{-r}<\rho<1$. Eventually $p_j\le\rho$ for every $j$, so $M_A\gg(\log L)^{2r}\rho^{-n}$. In particular $n/\sqrt{M_A}\ll1$ uniformly. This uses the cutoff $Y$.

For the [upper weights](windows.md#3-upper-weights-on-the-original-grid), replace $Q_Z$ by $Q^A_Z=Q_Z\mathbf1_{\text{row passes }A}$ and put $\mu_A(Z)=Q^A_Z/M_A$, $T_A=\sum_Z\mu_A(Z)$. Take $g_j$ to be the indicator of passing window $j$ on $B$, minus $q_j^{|B|}$. In the independent reference model these centered variables have diagonal covariance $P_{jj}=q_j^{|B|}(1-q_j^{|B|})$. Put $P_{jk}=0$ for $j\ne k$ and $E_{jk}=\int g_jg_k\,d\mu_A-T_A P_{jk}$. We need

$$
 \mathbb E_h T_A^2\ll1,\qquad
 \mathbb E_h E_{jk}^2\ll 1/M_A. \tag{4}
$$

Here are the changes to the [two-start calculation](windows.md#5-controlling-the-matrix-on-actual-prime-steps). The lattice comparison allows arbitrary active subsets of primes through $Y$. Inserting $A$ adds a single simultaneous survival condition with no expansion in the number of windows. For a separated pair, at a field of size $q$ in $A$, after conditioning on the step and the $2d$ prime-designated labels, the extra factor is $1-2r/(q-1-2d)$. Relative to $(1-1/q)^{2r}$ this is $1+O(q^{-2})$. The product over $A$ consequently contributes $p_A^2(1+O(1/x))$. For pairs sharing a center, keep only the first start's survival requirements for the upper bound. The same comparison with $r$ in place of $2r$ and $d$ in place of $2d$ contributes $O(p_A)$. Thus the second moment of the mass costs $O(1)$ for separated pairs and $O(1/M_A)$ for pairs sharing a center. All lattice errors are negligible since the normalizations involve only powers of $L$.

For the centered products the same shared-center bound applies by boundedness. In separated pairs, the tested windows $j,k$ lie outside $A$, so conditioning on $A$ leaves the reference calculation on them unchanged. Replacing the field probabilities there by independent ones costs $O(1/x)$ in the normalized sum. The centered expression $g_jg_k-P_{jk}$ has zero reference mean on each row, also when $j=k$. This proves (4).

Take the selector to be the indicator of primality on the designated positions. Apply [the finite estimate](windows.md#2-a-finite-estimate-for-testing-the-same-rows-repeatedly) with the uniform distribution on the $n$ remaining tests for $n>0$. Its $\kappa$ is at most $1/n$. Using (4) and Cauchy–Schwarz, then multiplying by $n$, bounds the left side of (1) by $O(1+n/\sqrt{M_A})$. The case $n=0$ is empty.

## 3. Processing all windows with bounded displacement

Partition $1,\ldots,m$ in order into blocks of length $w$ with a possibly shorter final block. Process blocks in their original order and use uniform independent permutations inside blocks, independently of $h$. Write $\pi_s$ for the test at stage $s$ and $A_s=\{\pi_1,\ldots,\pi_s\}$, with $A_0$ empty. Then

$$
 \boxed{\frac1m\sum_{s=1}^m \mathbb E_{\pi,h}
 (F_{A_s}-F_{A_{s-1}})^2
 \ll\frac{1+\log w}{w}.} \tag{5}
$$

The same result holds for the error in (3), using $A=A_{s-1}$ and $j=\pi_s$. Conditional on the order so far, with $u$ untested windows left in the current block, the next window is uniform among them. The distribution of $h$ is unchanged. Equations (2) and (3) bound each expected squared error by $O(1/u)$. Sum the harmonic series inside each block and use $\lceil m/w\rceil\le 2m/w$ for $1\le w\le m$. One can even choose a deterministic order independent of $h$ by taking at each stage the remaining window in that block minimizing the sum of both mean squared errors over $h$.

For example, $w=\lceil\sqrt m\rceil$ gives vanishing mean squared error with every displacement less than $w$. At every block boundary the surviving set equals the one produced in increasing order. With $w=m$ one gets $O((1+\log m)/m)$. On stages with $C_A\ge c M_A$ for fixed $c>0$, the squared rate error using $C_A$ as denominator in (3), multiplied by the indicator of that event, costs at most $c^{-2}$ times the displayed bound. There is no lower estimate here for the frequency of that event.

The displacement refers to step numbers. A small displacement in index can still be a very large change in the sizes of divisors. Nor does (5) control the signed sum of increments. A bounded number of bad stages can change the final count substantially.

## 4. A single fixed selector can bias every stage in increasing order

The following example concerns the proof method. It makes no assertion about genuine prime readings. Start with independent bits at all positions and windows, each passing with probability $q=1/2$. A window passes with probability $p=q^r$. Let $K$ be the length of the initial run of passing windows, using independent extra windows beyond $m$ to finish the run. Select each row once using an independent uniform mark, accepting with probability $a=3/4$ for even $K$ and $b=1/4$ for odd $K$. This is a common zero-one selector fixed before any tests are applied.

After $k$ consecutive passes in natural order the conditional selection probability is

$$
 f_k=\begin{cases}
 (a+pb)/(1+p)& k\text{ even},\\
 (b+pa)/(1+p)& k\text{ odd}.
 \end{cases}
$$

Indeed, the additional run length has probabilities $(1-p)p^\ell$. The selected surviving mass is $p^k f_k$, so its normalized value $f_k$ stays bounded away from zero while every increment has absolute value $(a-b)(1-p)/(1+p)$. Yet the original bits have exactly the reference law and the selector is bounded.

Even the shuffled predictor can fail at every such stage for $r\ge2$. Among selected survivors, the next window passes with probability $z=p f_{k+1}/f_k$, strictly between zero and one and different from $p$. Conditional on that next window failing, all its failing patterns retain their original relative frequencies, since $K=k$ for all of them. Thus each position passes with probability $u=z+(1-z)(q-p)/(1-p)$. The function $z-u^r$ is strictly concave with zeros at $p$ and $1$, so the shuffled prediction $u^r$ differs from $z$ for both parities. The discrepancy is a fixed positive amount in absolute value for each parity.

The same obstruction persists for the reference probabilities $q_j$ tending uniformly to $1/2$. Take the auxiliary tail constant at $q$. The backwards recursion is $f_k=(1-p_{k+1})a_k+p_{k+1}f_{k+1}$ with $a_k$ alternating between $a,b$. Comparing with the constant model gives a uniform error at most $\max_j|p_j-p|/(1-\rho)$ by geometric summation, tending to zero. The shuffled discrepancies persist by continuity.

A bound for every natural step therefore needs information about the actual primality selector beyond its size and the reference distribution of the screening bits.

## 5. Can the logarithm be removed for fully random order?

For the class of bounded selectors, (5) at $w=m$ has the correct order even in the independent reference model. Write $K$ now for the **total** number of failed windows among the $m$ and fix $\lambda=1/100$. Use an independent uniform mark as above to select a row with probability

$$
 \frac{1+\cos(\lambda\sqrt K+\phi)}2.
$$

We will choose one phase $\phi$ for the entire experiment. Conditional on passing $A$, the count $K$ is the number of failures among the remaining $n$ windows. Write $Z_A=\mathbb E(e^{i\lambda\sqrt K}\mid A\text{ passes})$. The normalized selected mass is $(1+\Re(e^{i\phi}Z_A))/2$.

Suppose window $j$ is tested next. Let $D$ count failures among the other $n-1$ remaining windows. Then

$$
 Z_A-Z_{A\cup\{j\}}=(1-p_j)\mathbb E
 \int_{\sqrt D}^{\sqrt{D+1}} i\lambda e^{i\lambda u}\,du.
$$

For large scales $1-p_j\ge1/3$ uniformly. For $n\ge4$ put $\mu=\mathbb E D\ge n/4$ and $\delta=\sqrt{D+1}-\sqrt D\ge1/(2\sqrt n)$. Replacing $u$ by $\sqrt\mu$ in the exponential gives an expected integral of magnitude at least $\lambda/(2\sqrt n)$. The replacement costs at most

$$
 \frac{\lambda^2}{\sqrt\mu}\mathbb E[\delta(|D-\mu|+1)]
 \le\frac{2\lambda^2}{\sqrt\mu},
$$

since $\operatorname{Var}D\le\mu$ and $\mathbb E\delta^2\le\mathbb E[1/(D+1)]=\int_0^1\mathbb E[t^D]\,dt\le\int_0^1 e^{-\mu(1-t)}\,dt\le1/\mu$ by independence. Consequently $|Z_A-Z_{A\cup\{j\}}|\ge\lambda/(12\sqrt n)$ for every such transition.

Averaging over uniform phase, the squared increment of the normalized selected mass has mean $|Z_A-Z_{A\cup\{j\}}|^2/8$. Summing over $n=4,\ldots,m$ and averaging the order, some single phase gives expected total squared increment $\gg\log m$. With constant $p_j$, every permutation even gives the same sequence of normalized masses. This shows why a better universal estimate would need more structure than bounded selection. It makes no claim of a lower bound for the actual prime counts.

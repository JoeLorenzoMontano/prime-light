# Where do the ten prime positions line up?

**Analytic draft and conditional reduction.** At the original radius, each position has many chances to be prime. One start must succeed at all ten. We split the question into how many ones each column contains and whether they fall in the same rows. The second question remains open even if we know the first ten totals exactly.

## 1. An exact finite comparison

Fix a matrix with $A$ rows and ten columns of zeroes and ones. Let $C_i$ be the sum of column $i$. Independently permute the entries of each column uniformly. Let $X'$ be the number of complete rows after shuffling, $p=\Pr(X'>0)$, $\lambda=\mathbb E X'$ and $b=\mathbb E X'(X'-1)$. For $1\le j\le A$,

$$
 a_j=\mathbb E\binom{X'}{j}
 =\binom{A}{j}\prod_i \frac{\binom{C_i}{j}}{\binom{A}{j}},
 \qquad p=\sum_{j=1}^A(-1)^{j+1}a_j,\qquad
 \lambda=a_1,\quad b=2a_2.
$$

Use zero for missing moments. Just count the $j$-subsets contained in each column, then use inclusion-exclusion. If any column is empty all three quantities are zero. Otherwise

$$
 0\le p-(1-e^{-\lambda})\le\frac{\lambda^2-b}{2}
 \le\frac{\lambda^2}{2}\sum_{i=1}^{10}\frac1{C_i}. \tag{1}
$$

For the first inequalities choose a uniform marked row independently. In each column missing the mark, move a uniformly selected one to the mark. This produces the conditional distribution given that the marked row succeeds, by symmetry within the other rows and independence of columns. If $W$ counts other successes afterward, then $W\le X'$ and $\mathbb E W=b/\lambda$. In fact the new count is size biased, because its probability of being $j$ is $j\Pr(X'=j)/\lambda$ by averaging the mark.

For $F(t)=\mathbb E(1-t)^{X'}$ this gives

$$
 0\le -F'(t)-\lambda F(t)
 =\lambda\big(\mathbb E(1-t)^W-F(t)\big)
 \le t(\lambda^2-b),\qquad 0\le t\le1.
$$

Use the telescoping bound on consecutive powers. Multiply by $e^{\lambda t}$ and integrate to get (1) since $\int_0^1 te^{-\lambda(1-t)}dt\le1/2$. For the last inequality, if $A\ge2$ then $b/\lambda^2=\prod_i(1-1/C_i)/(1-1/A)^9\ge1-\sum_i1/C_i$. The one-row case is immediate.

## 2. Changing the screen on genuine prime steps

Use the [definitions and two cutoffs](cycles.md#1-statement-for-genuine-prime-steps) from the column comparison. For $w=z,x$, retain each geometrically eligible start whose ten labels are screened through $w$. Write $A_w$ for their number and put ones in the positions with genuine prime norm. The column sums are exactly $C_{i,w}$ for large $S$, since all norms are much larger than $x$. The observed number $X$ of complete rows is the same for both cutoffs.

We need the concentration

$$
 \mathbb E_h\left(\frac{A_w}{n_R V(w)}-1\right)^2=o(1). \tag{2}
$$

Here are details for these cutoffs. At $z$ one can simply tile the start box by residues modulo $\prod_{p\le z}p=L^{o(1)}$. For each fixed unit step the fraction of allowed residues is $V(z)$ by multiplying the starts by $H^{-1}$. At either cutoff, norm equalities can be ignored at a negligible cost in normalized moments by the polynomial count of [§2](cycles.md#2-two-prime-endpoints).

For $x$ apply the [comparison for one or two starts](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples) in the four-sign prime experiment, which preserves $A_x$. Use block order $\lfloor\sqrt{L/\log x}\rfloor$. The ideal support is $x^{O(\sqrt{L/\log x})}=S^{o(1)}$, the relative errors tend to zero and the absolute errors beat every fixed inverse power of $L$ by the distribution estimate there. The inert tail $O(x^{-1/2})$ is negligible as well.

For a tuple of $j=1,2$ starts with all $10j$ centers distinct, the unit-residue survival probability above $z$ through $x$ is uniformly $(1+o(1))(d_x/d_z)^{10j}$. At regular primes use distinct forbidden residues in each field, ignoring primes dividing a center norm or difference norm at cost $1+o(1)$ by [the high-prime estimate](cycles.md#3-averaging-around-a-cycle). The small primes average to $(1+o(1))V(z)^j$ by tiling for each unit step. Pairs sharing a center, including equal starts, have only $O(R^2)$ choices since a shared center fixes the ratio of starts. Even using just the first start above $z$, they contribute at most

$$
 O\left(\frac{R^2(d_x/d_z)^{10}}{n_R^2 V(x)^2}\right)
 =L^{-10\epsilon+o(1)}
$$

to the normalized second moment. Removing them in the small-prime tiling also costs $o(1)$ after normalization there. Since $V(x)/V(z)\sim(d_x/d_z)^{10}$, the first and second normalized moments both tend to one. This proves (2).

Write $p_w,\lambda_w$ for the comparison in §1 at cutoff $w$. Put $D_{i,w}=C_{i,w}/M_w$ and $s=2C_{10}t^2$. The [column estimate](cycles.md) gives $D_{i,x}-D_{i,z}\to0$ in mean absolute value and $D_{i,w}=O_{\Pr}(1)$ by the first-moment upper bound. For $A_w>0$,

$$
 \lambda_w=n_R V(w)\theta_w^{10}
 \left(\frac{n_R V(w)}{A_w}\right)^9 \prod_{i=1}^{10}D_{i,w}.
$$

The prefactor $n_R V(w)\theta_w^{10}$ tends to $s$. By (2) the chance of $A_w=0$ vanishes. Hence $\lambda_x-\lambda_z\to0$ in probability. Moreover $M_w\to\infty$ at both cutoffs. For each positive column $\lambda_w^2/C_{i,w}=O_{\Pr}(1/M_w)$, since one factor $D_{i,w}$ cancels and the other factors are bounded in probability. Take this ratio to be zero on empty columns. It follows from (1) and boundedness that

$$
 \boxed{\mathbb E_h|p_x-p_z|=o(1),\qquad
 \mathbb E_h\left|p_w-\left(1-\exp\left[-s\prod_i D_{i,z}\right]\right)\right|=o(1).} \tag{3}
$$

This compares two **randomized reference probabilities** on the same genuine steps. The empirical [cube-root screen](../columns/README.md) lies beyond the cutoffs in this theorem.

## 3. What would finish the ten-position case?

Here is one sufficient pair of goals for every fixed $t>0$.

1. **Column sizes.** At the small modulus it suffices to prove

   $$
   \liminf \frac{1}{10}\sum_i\mathbb E_h D_{i,z}\ge1,\qquad
   \limsup \frac{1}{10}\sum_i\frac{\mathbb E_h[C_{i,z}(C_{i,z}-1)]}{M_z^2}\le1.
   $$

   Expanding the ten squares shows $\sum_i\mathbb E_h(D_{i,z}-1)^2\to0$, using $M_z\to\infty$ and the first-moment upper bound. This would force the reference coverage to tend to $1-e^{-s}$ by (3).
2. **Alignment.** At either cutoff prove the signed estimate

   $$
   \mathbb E_h[\mathbf1_{X>0}-p_w]=o(1).
   $$

   Equivalently, permute one successive column at a time and sum the ten changes in mean coverage, averaging over steps and the shuffles. Cancellation is allowed. For example, when replacing the first column let $J$ be the number of rows satisfying all nine other columns. The probability after this replacement is exactly $1-\binom{A_w-J}{C_{1,w}}/\binom{A_w}{C_{1,w}}$. The first change still depends on those nine simultaneous prime tests.

Together they imply the proposed first-radius law at depth two. Passing from $L$ to $\log h=L+O(1)$ follows by squeezing at nearby $t$, and $t=0$ is immediate. Neither goal is established here. The first is stronger than the needed convergence of the average in (3). The second cannot follow from the separate column totals alone. For example, with two rows and one success per column, putting every one in the first row guarantees coverage, while splitting them between rows prevents it. Both matrices have the same shuffled probability $2^{-9}$.

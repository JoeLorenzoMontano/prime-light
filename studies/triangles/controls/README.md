# What changes when the number is prime?

The normalized phase response follows the residue class of the target. On the matched numbers below, changing from a square to a nearby prime in the same class barely moves the pattern. Changing to the opposite class makes the original phase rule cancel exactly. We also prove how much sensitivity can be recovered in that class by changing the rule.

The distinction between a **distribution of phases** and the **total number of contributions** matters. The total is the sum of the positive divisors and already contains a primality criterion. We divide by it when comparing the phase distributions. The finite discrepancies after normalization may still contain arithmetic information.

## Comparison on 135 new targets

We took the smallest prime $p>2000$ for each of the 27 possible values of $p^2$ modulo 81, beyond the earlier 135-square run. Each square anchors a group of five odd numbers. We selected the closest prime and closest nonsquare composite in the same class modulo 648, then the closest such pair congruent to $-p^2$ modulo 81 and still 1 modulo 8. Ties go to the smaller integer. The 135 numbers ranged from 4,011,361 through 5,959,049. Each was within 0.11% of its anchor. [Study plan](PLAN.md)

For an odd target $m$, take the ordered quadruples of triangular numbers summing to $(m-1)/2$. Give mode $k$ a sign using $x=2k+1$. Let $Y$ be the sum of four signs in a uniformly selected contributing quadruple. We compare $V=\operatorname{Var}(Y)$, which governs the initial drop of the squared normalized magnitude at small phase error. Larger $V$ means greater sensitivity. This is not a comparison of the absolute thresholds for classifying primes.

| Target class | Sign rule | Primes, median V | Nonsquare composites, median V | Prime squares, median V | Residue prediction |
|---|---|---:|---:|---:|---:|
| $m=1\bmod3$ | Original 81 | 9.605605 | 9.606335 | 9.605034 | 9.605175 |
| $m=2\bmod3$ | Original 81 | 0 | 0 | impossible | 0 |
| $m=2\bmod3$ | Same signs as the paired square | 0.834236 | 0.833964 | impossible | 0.834019 |
| $m=2\bmod3$ | Opposite-class optimum at 81 | 5.552728 | 5.553073 | impossible | 5.552812 |

Each displayed median uses 27 targets. The largest total variation distance from the corresponding five-bin residue model was below 0.003831 across all 243 rows. The additional paired-square rule keeps the exact sign sequence fixed on both sides of the comparison. It shows that the large shift between classes persists even without recomputing the mask for the new number. The samples are deliberately matched, with no claim about the distribution of primes in a general population.

## Why the match holds in the limit

The triangular-number substitution gives four positive odd coordinates $x_i$ with $\sum x_i^2=4m$. For a fixed odd modulus $M=3^\ell$ with $3\nmid m$, the limiting model is uniform on the residue vectors satisfying the same equation modulo $M$. This works for primes, squares and nonsquare composites alike.

For completeness, apply the symmetric Hadamard matrix with rows $(++++),(++--),(+-+-),(+--+)$ to integer representations of $m$ as a sum of four squares. For odd $m$ the image consists of all odd solutions at $4m$ with coordinate sum divisible by four. The inverse is the same matrix divided by four. Flipping the first coordinate recovers the other half and leaves an even sign rule unchanged. The matrix is invertible modulo $M$. [Xiong, Theorem 1(2)](https://doi.org/10.3390/sym18122115) applies since $m$ is odd and its residue is a unit. There are finitely many residue classes at each fixed $M$, so the approximation to the phase histogram is uniform over them and over all even sign choices.

All $m=1\bmod3$ are squares modulo $3^\ell$. A square root mod 3 lifts one digit at a time since its double is a unit. Scaling each coordinate by the inverse of this root reduces the residue problem to $\sum X_i^2=4$. The original rule takes positive sign if $4m-x^2$ is 1 modulo 3, 18 modulo 27, or 0 modulo 81. Multiplying by a square unit preserves each condition. The period-81 limiting histogram is therefore the same for all these targets. This conclusion is asymptotic. Exact finite equality is not assumed.

## Exact cancellation for the opposite class

If $m=2\bmod3$, exactly two coordinates are units modulo 3 and two are divisible by 3. Indeed, each square contributes either 1 or 0, and the count of units must equal 2 modulo 3. For every unit $x$, $4m-x^2=1\bmod3$. For every multiple of 3 it is 2 modulo 3. The original rules of periods 3, 27 and 81 all give exactly two plus and two minus signs, hence $Y=0$ identically. The entire complex coefficient stays unchanged for **every** phase angle, at every such odd target. This part needs no limiting argument.

## A sharp replacement for the opposite class

**Claim.** Fix $m=2\bmod3$. On the uniform residue sphere at $4m$ modulo $M=3^\ell$, the largest variance of $\sum_i f(X_i)$ over real, reflection-symmetric $|f|\le1$ equals

$$
V_{\max}(3)=0,\qquad V_{\max}(M)=\frac{50}{9}-\frac{18}{M^2}\quad(\ell\ge2).
$$

Reflection symmetry means $f(x)=f(-x)$. For $M\ge9$ the same bound holds even without symmetry, and an even rule attains it.

Here is the proof for $\ell\ge2$. Put $L=M/3$. By permutation symmetry, put the two coordinates divisible by 3 first and call them $3a,3b$. For each unit coordinate $x$ put $t=(x^2-2m)/3\bmod L$. Each value of $t$ has exactly two roots $x$ modulo $M$, since $2m+3t$ is 1 modulo 3. Sampling the sphere now amounts to taking $a,b,t$ independently uniform modulo $L$, setting

$$
t'=-t-3(a^2+b^2)\pmod L,
$$

and choosing independent uniform root signs for $t,t'$. Every ordered configuration with these positions has the same probability. Both unit coordinates are individually independent of $(a,b)$, since $t'$ is uniform conditional on $(a,b)$. Thus the variance is the sum of the contributions from the two divisible coordinates and from the two units.

The variance is convex in $f$ as a squared norm of a linear map, so the maximum is attained at a sign vector. The divisible coordinates contribute at most $2(1-L^{-2})$, since $L$ is odd and the smallest possible absolute sign sum is 1. An even choice attaining this is positive for $\min(a,L-a)\le\lfloor L/4\rfloor$, taking $a$ from 0 to $L-1$.

For units, let $g(t)$ average the signs over the two roots and let $A,B,C$ be its three means conditional on $t=0,1,2\bmod3$. The map $t\mapsto t'$ averages a reflection and a random translation. The three-class means couple by reflection, while functions with mean zero on each class have operator norm at most $1/3$ under this averaging. To see this, a normalized character $e^{2\pi iht/L}$ goes to its conjugate multiplied by

$$
\left(\mathbb E_a e^{-2\pi i\,3ha^2/L}\right)^2.
$$

Outside the three characters factoring through reduction mod 3, the reduced denominator $D$ of $3h/L$ satisfies $D\ge3$. The multiplier has absolute value $1/D$. Indeed, squaring the absolute value of the single quadratic average and changing variables to the difference and sum of the two inputs gives $D^{-2}\sum_{u,v} e^{2\pi i c u v/D}=1/D$ for a unit $c$, because $D$ is odd. The characters form an orthonormal basis and conjugation permutes them, giving the bound.

Since $|g|\le1$, Cauchy–Schwarz on the mean-zero remainder gives

$$
\mathbb E[g(t)g(t')]\le \frac{A^2+2BC}{3}
+\frac13\left(1-\frac{A^2+B^2+C^2}{3}\right).
$$

The two unit signs have combined variance $2+2\mathbb E[g(t)g(t')]-4((A+B+C)/3)^2$. Writing $u=(B+C)/2$, $v=(B-C)/2$, the bound becomes

$$
\frac83+\frac89 A^2-\frac89(A+u)^2-\frac{16}{9}v^2\le\frac{32}{9}.
$$

Equality holds for $A=1$, $B=C=-1$. Take the unit sign positive exactly when $x^2=2m\bmod9$. Together the two independently attainable contributions give $32/9+2(1-L^{-2})$, as claimed. At $M=3$, any even rule is constant on units and gives the same sum for every quartet. If signs may distinguish the two units, their independent choices contribute at most two, attained by opposite signs.

By the uniform approximation above, the sharp finite-residue value also gives the limiting maximum for reflection-symmetric period-$M$ phases on these triangular-mode shells as $m$ grows with $M$ fixed. It gives no prediction of whether an individual target is prime.

## Reproduction

Run `python -B matched.py` in this directory with Python 3.10+ and NumPy. It checks all rows against [matched.csv](matched.csv). The `--quick` option compares pair matching against 219 small direct enumerations and checks the alternate mask on every opposite residue at moduli 9, 27 and 81. The `--write` option regenerates the archive. The main run uses exact pair counts in bounded arrays and checks totals against independent divisor sums. The last three columns are decimal displays computed from exact rational numbers.

The sign rules are named `anchor` for the original rule with the current target, `frozen` for the anchor's unchanged sequence, and `opposite` for the replacement. Columns N0 through N4 count actual ordered quartets by number of positive signs. M0 through M4 are the residue counts in the same order. The statistic tv is half the sum of absolute differences between the normalized histograms. The result has not undergone independent external review.

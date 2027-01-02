# One reading of the first survivor

**Finite inequality and conditional test for the limit.** The statement concerns information needed **after** a fixed divisor cutoff has been applied to all ten readings. Estimating the two probabilities below over large prime scales remains open.

## 1. Direct lower bound without a count moment estimate

Use the [original first-hit box](../README.md#definition-and-conjecture), including distinctness and the size and step exclusions. Apply any deterministic screen retaining every genuine start. For instance, remove proper prime divisors through $n^\beta$ at each reading $n$, with fixed $1/3\le\beta<1/2$. Let $v$ be the first survivor in increasing order of $(\max(a,|b|),a,b)$, if one exists. Write $\rho$ for its radius, with infinity for no survivor. The ordering must be independent of the random index below. Use $R_*$ for the genuine first radius.

Draw an index $J$ uniformly from the ten positions independently of the scale and candidate. For any finite $s$ let

$$
 F(s)=\Pr(\rho\le s),\qquad B(s)=\Pr(\rho\le s,\ n_J(v)\text{ composite}).
$$

This works under any distribution of the scales, including a fixed empirical sample. Then simultaneously for every $s$,

$$
 \boxed{F(s)-10B(s)\ \le\ \Pr(R_*\le s)\ \le\ F(s).} \tag{1}
$$

Indeed a first candidate with $d$ composite readings is flagged with probability $d/10$. If $R_*>s$ but $\rho\le s$, this candidate has $d\ge1$. Counting even false candidates followed by a genuine hit within $s$ can only weaken the lower bound. A tie in radius causes no problem. The factor ten cannot be decreased for general candidate lists, since a single candidate with just one composite can be the only one. For $k$ readings replace ten by $k$.

Take $s=\lfloor t(2\log S)^5\rfloor$ for fixed $t>0$. To obtain a positive lower limiting fraction of genuinely covered scales it is enough that

$$
 \liminf F(s)>0,\qquad
 \limsup B(s)/F(s)<1/10.
$$

For the second condition an upper bound on the average number of composite readings on the first survivor strictly below one suffices. This involves a selected candidate and can depend on every earlier start. Positive coverage at one fixed $t$ alone would leave the proposed first-radius distribution unresolved.

## 2. What the comparison model predicts

In the [independently marked Poisson model](marked.md), conditional on survival the status of a slot is independent of location. With $q=\log((1-\beta)/\beta)$, $T=2C_{10}t^2$, one obtains

$$
 F=1-e^{-T(1+q)^{10}},\qquad B/F=\frac q{1+q}.
$$

Thus (1) gives a positive lower bound in this model when $\beta>1/(1+e^{1/9})\approx0.472251$. The same threshold occurs in the [linear moment bound](frontier.md) for the whole population of starts. The two tests weight scales differently. Here every occupied scale contributes exactly one first candidate. At $\beta=0.49$ the benchmark flag rate is about 3.85%, allowing a gap of about 6.15 percentage points to the threshold. This is a prediction under the comparison assumptions. Neither the model nor matching a finite sample proves the required inequality for actual prime scales.

## 3. A simultaneous finite audit

Fix $N$ scales and a maximum radius. Let $f$ be the number with a first survivor by that cap and $m$ the unknown number of these first candidates that are false. Choose one independent uniform index on each occupied scale. Let $b$ count the flags. Conditional on the complete fixed sample, $b$ stochastically dominates a binomial random variable with parameters $m,1/10$. Couple each false candidate to its own uniform random number and use the same number for Bernoulli thresholds $1/10$ and $d/10$.

For $0<\alpha<1$ define

$$
 U(b)=\max\left\{0\le j\le f:
    \sum_{i=0}^{\min(b,j)}\binom ji9^{j-i}\ge\alpha\,10^j\right\}.
$$

The sum divided by $10^j$ is the corresponding lower-tail probability. If $U(b)<m$, the lower tail at $m$ is less than $\alpha$. For a binomial draw this event has probability at most $\alpha$ by summing through its largest qualifying count. Stochastic domination makes it no more likely for the actual draw. Thus with confidence at least $1-\alpha$, at least $f-U$ first candidates are genuine. Among all $N$ scales, at most $U$ can have any first-radius error up to the cap. In particular for every subradius at once,

$$
 \max(0,f(s)-U)\le \#\{R_*\le s\}\le f(s),
$$

where $f(s)$ is the number with a survivor by $s$. This uses the **same** $U$ at every radius. No simultaneous claim is made for bounds refitted separately at multiple cutoffs.

This confidence statement concerns only the random audit of a fixed list with an exhaustive initial screen. It needs no assumption of independence of readings, starts or prime scales. It gives no sampling confidence interval for the infinite-scale conjecture. [Trial design and verification](../probe/README.md).

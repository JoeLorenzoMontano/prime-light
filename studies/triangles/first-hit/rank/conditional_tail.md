# Independent numerical check of the rank-231 comparison

The [primary plan](PLAN.md) fixes a Monte Carlo test. This is a separate numerical audit of the **same reference distribution**, with the same statistic, rank and upper-tail direction. It does not change the prespecified decision rule.

## Mean and variance

Write $p=(1+\log 2)^{-10}$ and $q=1-p$. At a fixed cap $c$, let $K$ be the rank of the first success in independent Bernoulli trials. Set $Y=\mathbf1_{K\le c}-p\min(K,c)$. This is a sum of centered Bernoulli variables, the $i$th multiplied by the indicator of reaching that trial. This multiplier depends only on earlier trials. Each term thus has mean zero and is uncorrelated with every earlier one. Its variance is $pq\,q^{i-1}$. Summing gives $\mathbb E Y=0$ and $\operatorname{Var}Y=q(1-q^c)$. For $D$ averaged over $N$ independent scales, divide the sum of the individual variances by $N^2$.

## Direct upper-tail enclosure for common cap 231

This calculation requires the smallest early list to have at least 231 starts. Use $N=2048$, $c=231$, $r=1-q^c$. Let $x$ be the observed number of hits by rank $c$, counting at most one per scale. Let $t$ be the sum of trials used through that cap. The comparison model has $H\sim\operatorname{Binomial}(N,r)$ covered scales. Conditional on $H=h$, the $h$ successful scales have independent numbers of failures before their hits, each with probability $p q^j/r$ at $0\le j<c$. Write $P_h(k)$ for the probability of total $k$ failures on these scales. The other $N-h$ scales each consume $c$ trials. The event that the simulated statistic equals or exceeds the observed one is

$$
 k\le t+\left\lfloor\frac{h-x}{p}\right\rfloor-c(N-h)-h.
$$

Start with $P_0(0)=1$, using zero outside each support. The truncated geometric generating polynomial gives

$$
 P_h(k)=qP_h(k-1)+aP_{h-1}(k)-bP_{h-1}(k-c),
 \qquad a=p/r,\quad b=aq^c .
$$

The [driver](direct_null.py) encloses $\log 2$ by the first 35 terms of $2\operatorname{atanh}(1/3)$ and a geometric remainder. It checks that the endpoint bounds give identical integer cutoffs for every $h$. It checks the same agreement when rounding $q,a,b,r$ to the nearest multiple of $1/B$ for $B=2^{62}$. The [recurrence](conditional_counts.cpp) uses signed 128-bit products, rounding each updated entry to that same grid. Assertions check that each approximate probability row has absolute sum below $3/2$. The bounds on coefficients and the running value keep the intermediate absolute magnitudes below $2B^2$, well inside signed 128-bit range.

For one row, subtract the exact recurrence applied to the **approximate previous row**. In the equation with the exact $q$ on the left, coefficient rounding contributes at most $(3/2+3/2+3/2)/(2B)$ to the sum of absolute residuals. Entry rounding adds at most $(1+h(c-1))/(2B)$. Propagating the residual along the row with multiplier $q$ costs at most $1/p$. Propagating previous-row errors by the exact convolution does not increase absolute sums. Therefore every cumulative probability error is bounded by

$$
 \frac{(c-1)N(N+1)/2+6N}{2Bp}.
$$

The driver combines the resulting cumulative probabilities with the rounded binomial law using exact integer arithmetic. Replacing the exact success probability $r$ by the rounded one changes that law by at most $N/(2B)$ in total variation, by coupling the trials. The two bounds together are below $1.02\times10^{-8}$ here. This controls numerical error within the comparison model only.

To reproduce from the directory containing these files, compile with assertions enabled and use the observed integer counts $x,t$ as the final two arguments.

```sh
g++ -O3 -std=c++17 conditional_counts.cpp -o /tmp/conditional-counts
python3 -B direct_null.py /tmp/conditional-counts 1452 268897
```

# How many exact totals force a unique prime pattern?

[Proof by periodicity](PERIODS.md) · [Lean verification and scope](lean/README.md) · [Smallest sufficient counters](COUNTERS.md) · [All six-prime runs through one billion](../sixes/README.md)

**A sharp result for two specific sets of weights.** Write down 35 numbers in steps of 60 starting anywhere above 7. Encode a prime as 1 and anything else as 0. Slide the following 13 weights across this row, moving by one slot each time.

$$
(1,4,10,19,29,37,40,37,29,19,10,4,1).
$$

The 23 exact weighted sums uniquely determine the 35 bits **among all binary strings**. You do not have to tell the decoder which slots are multiples of 7 or give it any initial labels. With one fewer sum this guarantee fails for an actual prime pattern. For the seven weights $(1,3,5,6,5,3,1)$ the sharp worst case is 28 slots and 22 sums.

The upper bound uses just one fact about primes. Every seventh slot in the progression is divisible by 7, and all the numbers are larger than 7. It applies equally to any binary signal with those forced zeros. The lower bound uses actual primes. The result does not require a hypothesis about zeta zeros, a wave model or even a way to measure the totals. It is a statement about the *uniqueness of the answer given exact measurements*. Priority for this specific observation has not been established.

## Exact statement

Let $a>7$ be an integer. Define $x_j=1$ when $a+60j$ is prime, and 0 otherwise, for $0\le j<L$. Let $r\in\{0,\ldots,6\}$ be the first index where $7\mid a+60r$. For weights $w_0,\ldots,w_d$ the data are

$$
s_i=\sum_{j=0}^d w_j x_{i+j},\qquad 0\le i<L-d.
$$

For each fixed $r$, the following are the **smallest uniform sufficient lengths** over all such starts. The examples proving sharpness even have $\gcd(a,60)=1$.

| Length of weights | r = 0 | 1 | 2 | 3 | 4 | 5 | 6 | Worst-case number of totals |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 13 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 23 |
| 7 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 22 |

The sufficient lengths also hold for any positive step coprime to 7, with $r$ defined using that step. The examples establishing necessity concern step 60.

## Finite proof of sufficiency

Suppose another binary word $y$ gives the same totals. Set $u=x-y$. Then $u_j$ is in $\{-1,0,1\}$ and $u_{r+7k}\le0$ wherever defined, since $x_{r+7k}=0$. We impose **no** corresponding restriction on $y$. The last coefficient is one, so

$$
u_{i+d}=-\sum_{j=0}^{d-1} w_j u_{i+j}.
$$

A zero prefix of length $d$ forces the zero word. Check every other ternary prefix by this recurrence. A prefix is impossible if the extension leaves the ternary alphabet or a positive value occurs at an index congruent to $r$ modulo 7. The [exhaustive proof](unique.py) uses Python integers only. It checks 531,440 nonzero prefixes for the longer weights and 728 for the shorter ones. There are no survivors at the respective lengths above.

Here is the entire sufficiency check for a single phase in alternative pseudocode. The script reuses the same extensions across all seven phases.

```python
for prefix in product((-1, 0, 1), repeat=d):
    if not any(prefix):
        continue
    u = list(prefix)
    while len(u) < L:
        v = -sum(w[j]*u[len(u)-d+j] for j in range(d))
        if abs(v) > 1:
            break
        u.append(v)
    assert len(u) < L or 1 in u[r:L:7]
```

Any longer record includes this prefix. Once the prefix is fixed, the unit last coefficient forces all remaining bits. The exact proof check can be run with `python -B unique.py` from this directory.

## Why the length cannot be reduced

For the 13 weights take $a=24007$ and $L=34$. In zero-based indexing every position $j\equiv4\pmod 5$ is prime. Every position $j\equiv2\pmod 5$ is composite. Transfer the ones in the former class to the latter. The two resulting binary words have the same 22 weighted sums. Indeed, the weights add to 48 in each class modulo 5. Each complete window therefore loses and gains exactly 48.

At the next slot, $24007+34\times60=26047=7\times3721$. Continuing the old periodic difference would require this actual prime indicator to equal 1. More directly, the true 23rd total is 66. The alternative word could only produce 67 or 68. [Try the example](../../groups.html#limit).

For the seven weights take $a=143371$ and $L=27$. The ones at indices congruent to 3 modulo 4 can be moved to the zeros at indices congruent to 0 modulo 4. Each class contributes weight 6. Here too the first multiple of 7 occurs at index 6.

The script verifies both constructions by trial division and direct comparison of totals. Removing the first $6-r$ slots from each pair gives the examples one slot short for all other phases. Further truncation on the right preserves the ambiguity for all shorter lengths admitting a full window, since the words already differ within the first window. With no complete window there are no measurements.

## Why repetition appears

The two weight polynomials factor as $U_4^2 U_3 U_5$ and $U_4 U_3 U_2$, where $U_m=1+z+\cdots+z^{m-1}$. For the first filter, the polynomial divides $(1-z^{60})^2$. For the second, it divides $(1-z^{12})^2$. Thus every difference word satisfying the recurrence has zero second difference at lag 60 or 12 respectively, whenever all the terms fit. This follows by taking linear combinations of shifted recurrence equations.

For a long enough word each residue subsequence is an arithmetic progression with at least four entries in a three-element alphabet. It must be constant. After seven full periods, each such subsequence has passed a slot divisible by 7 since neither period is divisible by 7. Every difference is then nonpositive. The positive weights and zero totals force the difference to vanish. That hand proof gives looser sufficient lengths of 420 and 84. The short finite proof above resolves the exact thresholds.

This is a decoder guarantee. A real-valued error strictly below one half on **every** total allows correct rounding and hence the same conclusion. Larger errors can make the equations inconsistent, or can change the answer. The [uniform grid estimate](MARGIN.md) and the [simulated measurements](README.md) address different parts of that problem.

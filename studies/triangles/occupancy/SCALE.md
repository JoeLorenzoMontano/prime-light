# Six points between two scales

[Run the explorer](../../../occupancy.html#scale) · [All 74 examples](sixes.csv) · [Trial division and coordinates](scale.py) · [Lean checks](../lean/Scale.lean) · [Main study](README.md)

We noticed this pattern **after** counting the lines. The contraction and remainder arguments are exact. The example counts are exploratory. No priority claim is intended.

## A forced contraction

Use integer coordinates with squared norm $N(x,y)=x^2+3y^2$. Take a straight line of six increasing prime norms above 7, with equal shortest steps $W=(3u,v)$ and $3u^2+v^2=4$. Label the six positions $1,\ldots,6$. Extend one step on each side to positions 0 and 7.

Modulo 7 the norm factors as $(x-2y)(x+2y)$. Along the line each factor has a nonzero slope because the product of the slopes is $N(W)=12\bmod 7$. Each factor therefore has exactly one root per seven positions. Neither root can occur in positions 1 through 6. Both roots must coincide at 0 modulo 7. Hence **both coordinates of both flanking points are multiples of 7**.

Write the left endpoint as $7X$, with $X=(x,y)$. The right endpoint is $7(X+W)$. Thus a six-prime line specifies a unique oriented segment from $X$ to $X+W$. Its endpoints are grid neighbors, including the possibility of a point on the axis. Their norms need not be prime. Conversely, expanding any such segment by 7 gives six interior points whose norms automatically avoid 7, since at index $i$ the residue is $12i^2\bmod 7$.

This also constrains the [signed four-wave count](../trace/README.md). For canonical prime points $A=1\bmod3$, so $x=1\bmod3$ and the count at point $i$ must satisfy

$$
2A_i=14x+6ui\equiv14+6ui\pmod {42}.
$$

The only slopes are $0,6,-6$. In a minimum-span line, $g=6$ forces the vertical step by the parity of $g=Au+Bv+2$ and $A+B$ odd. Then $u=0$, $B=2$ at the first prime and $A=7x$ is odd. So every such minimum line has the **same reading at all six points**, and this common reading is 14 modulo 84. The exact value can change from line to line.

## Eight simultaneous prime conditions

Put $d=(N(X+W)-N(X))/6=xu+yv+2$ and $t=|xv-3yu|$. For an increasing six-point line with first gap $6g$, we have $g=7d-8$ and $s=7t$ in the [main parametrization](MATH.md). In particular $d\ge2$. The two smaller norms are

$$
Q_\pm=(t^2+3(d\pm2)^2)/4 .
$$

The eight positions on the enlarged grid obey

$$
4N(7X+iW)=49t^2+3(7(d-2)+4i)^2,\qquad 0\le i\le7.
$$

At 0 and 7 these are the numerators of $49Q_-$ and $49Q_+$. Our eight primality conditions concern the **two smaller endpoints and the six enlarged interior points**. At $d=2$ the first small norm is a square. Thus the minimum-span example cannot have two prime endpoints after contraction.

At 13 the factor 49 is invertible. Testing the eight numerators modulo 13 therefore tests all eight conditions for obstruction by 13. Exact enumeration gives

| $d\bmod13$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Surviving $t\bmod13$ | 5 | 2 | 0 | 1 | 4 | 3 | 0 | 0 | 3 | 4 | 1 | 0 | 2 |

For all eight numbers to be primes above 13, **$d$ must avoid 2, 6, 7 and 11 modulo 13**. [Scale.lean](../lean/Scale.lean) checks periodicity, the table and contraction from the two vanishing projections. At the left endpoint these projections are $g-6$ and $\pm s$, both zero modulo 7 by the six-position test.

For $d\ge3$ these are the only fixed-prime obstructions to the eight polynomials on the permitted parameter progressions. Indeed choose $t$ odd for odd $d$ or $t=d\bmod4$ for even $d$, in either case avoiding 3. All eight values are then 1 modulo 6. At 5 and 11, $-3$ is a nonsquare and nonzero $t$ always works. At 7 the six interior positions are safe and the smaller pair excludes at most four residues. At primes above 13 the eight quadratics exclude at most 16 residues in total. These local statements do not establish simultaneous primality.

## Example 73 in the explorer

Of the 74 scanned six-point lines, 60 contracted to two composite norms, eight to a prime only on the left and five to a prime only on the right. Exactly one gave two prime norms. Here $X=(-628715,628726)$, $W=(3,1)$, $d=13$ and $t=2514893$.

| Position | Norm |
|---|---:|
| Smaller left endpoint | 1,581,171,700,453 |
| Smaller right endpoint | 1,581,171,700,531 |
| Enlarged interior 1 | 77,477,413,322,671 |
| Enlarged interior 2 | 77,477,413,323,169 |
| Enlarged interior 3 | 77,477,413,323,691 |
| Enlarged interior 4 | 77,477,413,324,237 |
| Enlarged interior 5 | 77,477,413,324,807 |
| Enlarged interior 6 | 77,477,413,325,401 |

[scale.py](scale.py) checks all eight by trial division. The smaller primes are consecutive in the sequence 1 modulo 6. The six larger values have intervening primes even in that sequence. The denominator of 74 was selected for six prime interior values. One match among these lines gives no estimate of how often a random smaller prime pair succeeds.

A clean next experiment would start from new smaller pairs sorted by $d\bmod13$ and predict the count of six prime interiors **before** expanding them. It should include the four forbidden classes as checks and compare ordinary divisibility screens on the same candidates.

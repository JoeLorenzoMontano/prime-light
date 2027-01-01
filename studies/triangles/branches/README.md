# The smallest three-round starting pair

[Try every edge](../../../center.html#choice) · [Original middle-pair study](../center/README.md) · [Four fives](four/HUNT.md) · [An analytic result for scattered prime dots](SCATTERED.md)

**Question.** Start with a shortest grid edge whose two values are distinct primes above 7. Stretch by any whole number at least two. A round succeeds if every interior dot has prime value. Choose *any two adjacent interior dots* as the next edge, then repeat. How small can the lesser starting prime be for three successful rounds?

**Computational result.** The minimum in this model is **78,066,127,929,919**, paired with **78,066,144,330,121**. The only successful three-round choice at this minimum uses three fives and keeps the middle pair each time. Equivalence here means equality of the starting numbers and the sequence of edges in order from the smaller parent. Drawing a reflected grid does not create a new example.

| Stretch | New primes | Which pair carries on? |
|---|---:|---|
| 5× | 4 | Dots 2 and 3 |
| 5× | 4 | Dots 2 and 3 |
| 5× | 4 | No next choice works |

The [14-prime certificate](../center/verify_paths.py) establishes existence. The finite search below establishes minimality, subject to the correctness of the computation. Lean verifies specified algebraic steps. No claim of historical priority, a formula for consecutive ordinary primes or a result on the Riemann hypothesis is made.

## The middle is forced when continuing with five

Use $N(a,b)=a^2+3b^2$, coordinates $X=(a,b)$, step $W=(3u,v)$ with $N(W)=12$, and parents $p=N(X)$ and $q=N(X+W)$ with $q>p>7$. Both primes are 1 modulo 6 since their norms are squares modulo 3. Write

$$
d=(q-p)/6,\quad t=|av-3bu|,\qquad 4p=t^2+3(d-2)^2.
$$

In particular $d\ge1$ and $t>0$, since $t=0$ would give a multiple of 3. Along a stretch by $m$, the interior values at $1\le i<m$ are

$$
N(mX+iW)=m^2p+mi(q-p-12)+12i^2.
$$

All interior values exceed the left endpoint's old value. Indeed the length is at least $m\sqrt p-i\sqrt{12}>\sqrt p$ since $p\ge13$. This remains true when taking the next step in grid order even if its endpoint values run backwards. The [integer scale proof](../lean/ScaleLimit.lean) leaves only 5 and 7 as possible scales.

**Rule 1.** For any complete 5× row the incoming $d$ and $t$ are multiples of 7. Modulo 7 the norm factors into two lines. On the enlarged segment both endpoints have nonzero residue because they are 25 times the old primes. Neither factor can vanish at indices 0 through 5. The slopes are nonzero since their product is 12 modulo 7. Both lines therefore vanish at index 6, giving $5X+6W=0\bmod7$, equivalently $2X+W=0\bmod7$. Taking the two projections gives the claim. See [Five.lean](../lean/Five.lean) for a direct residue proof.

With $i,i+1$ chosen from a row of scale $m$, the updated parameters are

$$
d'=md+4i+2-2m,\qquad t'=mt.
$$

For $m=7$, the first term in $d'$ vanishes modulo 7. For a successful $m=5$ it vanishes by Rule 1. In either case the only eligible $i$ with $7\mid d'$ is $(m-1)/2$. **Every continuation by five must start from the middle.** An off-center choice has prime parents above 7, so its failed test forces a multiple of 7 in the new interior.

**Rule 2.** After a 5× row, trying 7× from *any* pair produces points $35X+(7i+j)W$ with $1\le j\le6$. There is always a $j$ with $5\mid 7i+j$. Both coordinates are then divisible by 5, so the norm is divisible by 25.

| Pair after 5× | Forced multiples of 25 in the next 7× row |
|---|---|
| 1 and 2 | Dot 3 |
| 2 and 3 | Dots 1 and 6 |
| 3 and 4 | Dot 4 |

[Choice.lean](../lean/Choice.lean) checks the update, the middle criterion and the multiple of 25. Thus any run consists of sevens followed by fives, with either count possibly zero. **A noncentral choice can succeed only between two sevens.** This is attained. From 51,111,694,799,881 and 51,111,727,695,493 the second and third of the six new dots give six more primes at 7×. The middle pair gives just one prime in that row. [Independent certificate](verify_edge.py).

## Covering every smaller starting prime

Let $P=78{,}066{,}127{,}929{,}919$. The parent identity gives $d\le 2+\lfloor\sqrt{4P/3}\rfloor=10{,}202{,}363$ and $t\le\lfloor\sqrt{4P}\rfloor=17{,}671{,}007$ whenever $p\le P$. We used the enclosing rectangle $3\le d\le10{,}300{,}000$, $1\le t\le17{,}700{,}000$. The parameterization can overcount grid edges. Testing a superset is sufficient for exclusion.

* At $d=2$ the first number is a square. At $d=1$ every required prefix below forces a multiple of 7 or 13, checked over all residues by [minimum.py](minimum.py).
* For $7<p\le997$, including $d=1$, the same script handles all 474 candidate pairs directly using proper divisors or failed Fermat tests. This allows a value to equal a screening prime.
* For all larger parents in the rectangle, rejecting a multiple of any prime through 997 is safe. The other parent is larger, and each new interior exceeds the old left value.

Only seven separate searches are needed. A start with five forces `555`. A start with seven followed by five forces `755`. For two sevens we try all five choices of edge after round one. Any success then needs one of ten continuations, all tested directly.

| Prefix | First edge chosen | No divisor through 997 | Also passed all base-2 Fermat tests |
|---|---|---:|---:|
| 555 | 2–3 | 587,879 | 1 |
| 755 | 3–4 | 977,921 | 0 |
| 77 | 1–2 | 3,542,409 | 0 |
| 77 | 2–3 | 1,449,652 | 1 |
| 77 | 3–4 | 2,901,296 | 2 |
| 77 | 4–5 | 1,451,367 | 0 |
| 77 | 5–6 | 3,543,080 | 2 |

Counts include some starts above $P$ inside the rectangle. A Fermat pass is only a screen. The five `77` candidates each have five neighboring pairs and two possible scales. All **50** attempted continuations have an explicit composite witness. The surviving `555` is the certified example. A separate three-five run using the [four-round sieve](four/search.cpp) shortened to three rounds also gave the same 587,879 survivors and single complete hit.

The [C++ search](paths.cpp) carries each position as $(M,k)$ with $4N=(Mt)^2+3(Md+2k)^2$. After the first seven the center shifts by $2(i-3)$ in $k$, multiplied by 7 at the next stretch. For each prime the search marks the forbidden $t$ residues given $d$. It combines 2, 3, 7, 13 and 19 into a period of 20,748 and intersects bit masks for 5 and the split primes through 211. Remaining tests go through 997. A failed base-2 test then certifies a composite. An independent Python implementation uses the two-parent recurrence and gcds for full-width comparison strips. [Stored counts, sums and candidates](paths.json).

## How hard is a fourth five?

[The later extension](four/extension/README.md) reaches 22.5 quadrillion and includes another certified three-five example. [A separate study](../paths/README.md) proves restrictions on long paths and gives examples with a longer step.

The first fourth-round value of the record pair is 30,494,584,410,412,701,277, divisible by 19. Indeed $d+5t\equiv16\bmod19$ forces that factor. All four new values are composite.

Across the [much larger search](four/HUNT.md) with $d,t\le10^8$, **no four-five run occurred**. This excludes every start with smaller prime at most 2,500,000,000,000,000 for four successive fives. Rule 1 handles gaps 6 and 12 and makes this exclusion independent of the chosen edges. The larger search is specific to four fives. Mixed sequences at that bound were not covered.

At four fives the exact local gap tests are $7\mid d$ and $d\not\equiv\pm2,\pm3,\pm4\bmod19$. At six fives both $d,t$ must be multiples of 133, giving a starting gap divisible by 798. To verify the gap tests [local.py](local.py) enumerates which $d$ admit some $t$ modulo each prime through twice the number of forms. At 2 and 3 take odd $t$ for odd $d$, $t\equiv d\bmod4$ otherwise and $3\nmid t$. Above the enumeration bound each quadratic rules out at most two residues. For the necessary restrictions at 7 and 19 the smallest possible starting value after imposing $7\mid d,t$ is at least 31. Absence of a local obstruction does not guarantee primality.

## Reproduction

Use Python 3.10+ with assertions enabled. The first three checks use the standard library. For the independent strips and full search use a 64-bit Linux g++ toolchain with GMP and OpenMP. For the last search also install SymPy. See [four/HUNT.md](four/HUNT.md) for details. The full searches can take several minutes.

```sh
python -B minimum.py
python -B local.py
python -B verify_edge.py
node check.js
lean -DwarningAsError=true ../lean/Choice.lean
lean -DwarningAsError=true ../lean/Five.lean
OMP_NUM_THREADS=4 python -B minimum.py --strips
OMP_NUM_THREADS=4 python -B minimum.py --full
OMP_NUM_THREADS=4 python -B four/audit.py --full
```

## Separate research question

Can many prime dots occur with no completed rows? [Scattered primes](SCATTERED.md) gives a concrete example with exactly three isolated prime dots. It also gives an argument for any prescribed count of isolated hits, relying on a theorem stated in a 2024 preprint. That argument allows composite starting values and evaluates the formulas beyond the first failed round. Whether arbitrarily long sequences of complete rows exist remains open.

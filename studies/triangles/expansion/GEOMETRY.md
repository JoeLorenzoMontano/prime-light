# How far can a prime segment grow?

[Results and code](README.md) · [Earlier grid](../angles/GEOMETRY.md) · [Signed reading](../trace/README.md) · [Previous contraction](../occupancy/SCALE.md)

These are arguments for this grid model. The proof files cover the portions specified below. We make no claim of historical priority.

## 1. A sharp bound on whole-number enlargements

Work in integer coordinates with $N(a,b)=a^2+3b^2$. Let $X=(a,b)$ and take one shortest step $W=(3u,v)$ with $3u^2+v^2=4$. Assume $p=N(X)$ and $q=N(X+W)=p+6d$ are primes above 7 and $d\ge3$. Put $t=|av-3bu|$. The earlier square criterion gives $4p=t^2+3(d-2)^2$. Enlarging an edge by an integer $m\ge2$ and testing strictly interior positions gives

$$
R_m(i)=N(mX+iW)=m^2p+6mi(d-2)+12i^2,\quad 1\le i<m.
$$

Equivalently $4R_m(i)=(mt)^2+3(m(d-2)+4i)^2$. The endpoint norms $m^2p,m^2q$ are composite. All interior numbers here exceed 7.

**Only 5 and 7 can give an entirely prime interior.** At 2, 3, 4 and 6 the first interior number is 12 modulo m, hence divisible by 2 or 3. At all $m\ge8$ there are at least seven interior positions. Modulo 7 the norm factors as $(x-2y)(x+2y)$. The slopes multiply to $N(W)=12$ modulo 7, so each linear factor has a root in every seven positions. See [ScaleLimit.lean](../lean/ScaleLimit.lean) for all integer m and [Expansion.lean](../lean/Expansion.lean) for the sevenfold formula.

**Both can occur for the same pair.** Choose $X=(1369762,3697935)$ and $W=(3,1)$. Here $d=5067699$ and $t=9724043$. Trial division in [verify_joint.py](verify_joint.py) proves that the two parents, the four fivefold interiors and the six sevenfold interiors are twelve distinct primes. Hence ten is the maximum total number of interior prime positions across complete whole-number enlargements of a single such segment. Individual primes can occur at other scales.

| Row | Prime norms in grid order |
|---|---|
| Original | 42900417729319, 42900448135513 |
| Fivefold | 1072510595263897, 1072510747294843, 1072510899325813, 1072511051356807 |
| Sevenfold | 2102120681579917, 2102120894423227, 2102121107266561, 2102121320109919, 2102121532953301, 2102121745796707 |

The signed four-wave reading is twice the horizontal coordinate after choosing its sign to give remainder 1 modulo 3. At 5× this reverses the sign and at 7× it preserves it. Thus

$$
-2(5a+3ui)+2(7a+3u(i+1))=2a+2(a+3u).
$$

For $i=1,2,3,4$ the paired readings all sum to 5,479,054. This algebraic cancellation does not test primality.

## 2. Small divisors that force failure

For 5× success, the whole list of six positions from 0 to 5 must avoid 7, since the endpoints are 25 times the original primes. Both linear factors must vanish at index 6. Hence $5X+6W=0\bmod7$, which gives $d=t=0\bmod7$ using the projections above. Conversely these residues avoid 7 on all six positions. This explains the restriction used in [replicate.cpp](replicate.cpp).

For 7× success, the [earlier argument](../occupancy/SCALE.md) excludes $d=2,6,7,11\bmod13$. A finer test uses only the two endpoint remainders. Modulo 13 the enlarged polynomial in i has leading coefficient $-1$ and splits when the grid square criterion holds, since $-3$ is a square. Its two roots must avoid positions 0 through 7. Thus it equals $-(i+a')(i+b')$ modulo 13 with $a',b'$ in 1 through 5. Evaluating at the two endpoints gives

$$
(3p,3q)\equiv(a'b',(6-a')(6-b'))\pmod {13}.
$$

Conversely these two values determine the quadratic with fixed leading coefficient. [Expansion.lean](../lean/Expansion.lean) checks that 15 of 66 possible ordered endpoint residue pairs pass, or 25 of 121 parameter pairs $(d,t)$ when each square root is counted. Neither fraction is an observed prime rate.

For both scales together, [Joint.lean](../lean/Joint.lean) checks the exact tables modulo 7, 13 and 19 and the displayed wave identity. For all twelve primes above 19, a necessary condition on d is

* $d=0\bmod7$,
* $d=0,\pm4,\pm5\bmod13$,
* $d\not\equiv\pm2,\pm5,\pm8\bmod19$.

These are also sufficient for absence of a fixed prime divisor of the product as t varies in the allowed progressions. At 2 and 3 take the same admissible t as for the parents. At 5, 11, 17 and 23 the nonsquare $-3$ makes nonzero t safe, with the 5× interior constants nonzero at 5. Primes larger than 24 forbid at most 24 residues in total. The Chinese remainder theorem combines finite sets of these restrictions. This supplies no guarantee that all twelve numbers are prime.

## 3. A chain of fourteen primes and an unavoidable stop

Use a different segment, $X=(-21824501,1086674)$ and $W=(-3,-1)$. The two parents are 479851425045829 and 479851549472803. All six positions from 1 to 6 in the first 7× expansion give primes. Take the central edge from position 3 to 4, then repeat on that edge. This tests only indices 22 through 27 in the 49× segment. All six give primes again. [verify_central.py](verify_central.py) checks the coordinates and Lucas certificates for all 14 distinct primes. In the third round **all six fail** the Fermat base-2 congruence. The first, 56454047517874785007, is divisible by 109.

**No fixed pair can continue down the center forever.** The new left point is $X'=7X+3W$ with the same step W. After r expansions the left point satisfies $2X_r=7^r(2X+W)-W$. For $r=p-1$ we have $7^r=1\bmod p$ by Fermat's little theorem since p is prime above 7. Thus $X_r=X\bmod p$ and $p$ divides $N(X_r)$. This norm is strictly larger than p by the expansion formula. If all previous rounds succeeded, this one fails. The bound can be very loose. The argument concerns the central choice only.

**At any fixed finite depth there is no universal small-divisor obstruction when the original pair may vary.** Here is a more general way to test branching.

## 4. Repeated sevenfold expansions

Take a finite rooted pattern with original endpoints and all six interior positions required at each expansion. A new expansion may use any edge between adjacent interior positions of the previous expansion. Put all required points at a common scale $7^L$ by multiplying earlier indices by 7 at each level. This multiplication of coordinates preserves divisibility away from 7. Call the resulting index set J. At the common scale the doubled-coordinate norm formula has numerator

$$
(7^L t)^2+3(7^L(d-2)+4j)^2,\qquad j\in J .
$$

For primes $\ell>7$ with $\ell=1\bmod3$, the two linear factors modulo $\ell$ each have a root as a function of j. If J covers every residue modulo $\ell$, at least one required number must be divisible by $\ell$. This prevents a pattern with all prime values above $\ell$.

Conversely, if a residue is missing, set $t=0$ modulo $\ell$ and choose d so the second term vanishes at that missing residue. Both roots coincide there. For primes above 3 congruent to 2 modulo 3, take nonzero t. At 7, handle each new group of interior positions at its own scale, where none is divisible by 7, and use $d=t=0\bmod7$ for the original endpoints. At 2 and 3 take odd d and odd t with $3\nmid t$. Choose d and t simultaneously by the Chinese remainder theorem for primes through $2|J|$ together with 2, 3 and 7, choosing $d\ge3$. For any larger prime, fixing d leaves at most $2|J|$ forbidden residues of t. This proves local admissibility, meaning no one prime forces failure. It does not prove simultaneous primality.

* At the second expansion level only three of the five edges can succeed at most. At 13, the earlier required positions leave only residues 4, 5, 6, 11 and 12 available as roots. Every odd edge covers 11 and 12, every even edge covers 4, 5 and 6. Mixing parities is impossible for prime values above 13. [verify_branches.py](verify_branches.py) checks this argument and the attainable residue patterns.
* At the third level the upper bound is five successful edges across the tree for norms above 19. [verify_tree.py](verify_tree.py) enumerates every permitted subset after excluding coverage of 13 or 19. The only locally admissible pattern attaining five has second-level edges 1, 3, 5 and third-level edges 11, 22, 24, 26, 37 in common index coordinates. This describes **56 primality conditions**. It is not a 56-prime example.
* For the central chain alone, at each level r the doubled displacements of its interior indices from the midpoint at scale $7^L$ are $(2i-7)7^{L-r}$ for $1\le i\le6$. The endpoints have displacements $\pm7^L$. None is zero modulo any split prime above 7. The midpoint residue is always missing. Thus every specified finite depth passes the local test for some parameters. Existence of arbitrarily deep prime chains remains unproved.

The finite tree checks and the central stopping argument are separate from the Lean formalizations.

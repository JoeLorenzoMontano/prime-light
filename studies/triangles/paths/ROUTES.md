# Long runs of sevens force repeated choices

See the [order and midpoint proofs](../branches/README.md) and the [count across both scales](TOTAL.md).

A sevenfold stretch creates six interior dots. The digit $i=1,\ldots,5$ selects dots $i,i+1$ to stretch next, keeping the original orientation. A word of **$n$ digits describes $n+1$ sevenfold rounds**. We count both a route and its reflection if the words differ. The original edge is oriented from the smaller prime. We allow a final sequence of $b$ fivefold rounds. By the earlier order and midpoint rules, all choices leading into a five have to be central. They are implicit in $b$.

A route **passes the local tests** if for each prime $\ell$ there exists a starting edge for which none of the required values is divisible by $\ell$. The edge can depend on $\ell$. The Chinese remainder theorem then handles any finite list of tests together. This criterion permits composite values.

## Results

* **There are never more than 2,117 locally allowed words at a fixed length.** The maximum occurs at 12 choices, when there are $5^{12}=244,140,625$ possible words. Appending fives can only remove words.
* **From 40 choices onward, every digit except possibly the first two and last two is the same.** This applies even to routes that will switch to five.
* With no subsequent five and $n\ge118$, the exact number is **27, 25 or 23** according as $n$ leaves remainder 0, 1 or 2 modulo 3.
* With exactly one subsequent five the count is **7** for $40\le n\le299$ and **5** thereafter. With two or more subsequent fives the count is **5** for every $n\ge40$.
* **No fixed starting pair can continue through infinitely many complete prime rows**, even with a free choice of adjacent interior pair at every step.

These are computer-assisted finite arithmetic arguments combined with induction. Passing a test does not show that a prime realization exists. No historical priority is claimed.

## Why a short window controls the entire path

Write $N(A,B)=A^2+3B^2$ and let $W$ be a step with $N(W)=12$. At primes $\ell\equiv1\bmod3$, $\ell\ge13$, the norm factors into two linear coordinates $L_\pm(A,B)=A\pm hB$ with $h^2=-3\bmod\ell$. Indeed a nontrivial cube root of unity exists in this field, so $z^2+z+1=0$ has discriminant $-3$ a square. Each $L_\pm(W)$ is nonzero.

For an edge $X,X+W$ and either linear coordinate put $y=-7L(X)/L(W)\bmod\ell$. This is the unique index where $L(7X+jW)=0$. Both original endpoints and every new interior avoid this zero just when $y\in\{8,\ldots,\ell-1\}$. Keeping pair $i$ changes $X$ to $7X+iW$. The next forbidden index becomes

$$
y'=7(y-i)\pmod\ell.
$$

Discard a state when its new index is in $0,\ldots,7$. To enter the first five use $y'=5(y-3)$ and discard $0,\ldots,5$. For later fives use $5(y-2)$ with the same discards. A surviving initial state suffices for both coordinates, since $X=-(y/7)W$ gives that state in both.

No other primes need checking for these routes. One may fix $W=(0,2)$. At 2 and 3 take $X=(1,0)$. At 7 take $X=W$ initially. The 7× interior positions are then nonzero multiples of $W$ modulo 7, regardless of later choices. Switching through the central pair makes the doubled midpoint zero modulo 7 and keeps it zero on every centered five. Its four new interior positions are then $\pm W/2,\pm3W/2$. At an odd prime $\ell\equiv2\bmod3$, the norm vanishes only at the zero vector. Choose $X$ independent of $W$ there. This works throughout unless a scaling factor is zero modulo $\ell$. At 5 every fivefold interior is a nonzero multiple of $W$ modulo 5. Integer lifts can make the starting coordinates arbitrarily large with increasing endpoint values.

For pure sevens each tested dot has form $MX+aW$ with $M$ a power of 7. Its forbidden ratio is $a/M\bmod\ell$. There are $8+6n$ positions. Thus primes larger than that cannot cover all possible ratios. This gives a second, direct way to check a word.

Every consecutive subword of a passing word must pass, since its rows are among the original requirements. [routes.py](routes.py) starts with the empty word, extends by one digit, and requires both the old prefix and suffix to have passed before testing all ratios. At length 40 only primes through 248 are needed. This is exhaustive by induction.

| Choices | Possible words | Passing words |
|---:|---:|---:|
| 2 | 25 | 25 |
| 3 | 125 | 81 |
| 6 | 15,625 | 543 |
| 12 | 244,140,625 | 2,117 |
| 20 | $5^{20}$ | 707 |
| 30 | $5^{30}$ | 165 |
| 40 | $5^{40}$ | 35 |

All 35 survivors at length 40 have a constant middle 36 digits. Consecutive 40-digit windows overlap in 35 of these middle digits. Hence the same constant persists throughout the middle of every longer word.

## All lengths at once

Use $u[c]v$ to mean prefix $u$, a run of digit $c$ filling the remaining length, then suffix $v$. A dash denotes the empty string. From the first and last windows the following table gives **necessary** choices. Also include reflections $i\mapsto6-i$ for $c=1,2$.

| $c$ | Possible $u$ | Possible $v$ |
|---|---|---|
| 1 | – | –, 3, 32, 5 |
| 2 | –, 1, 21, 3 | –, 4, 43 |
| 3 | –, 1, 2, 4, 5 | – |

To decide each combination at every length, use the fixed forbidden index $y_*=7c/6$ during the constant run. None of $7c-6j$ for $0\le j\le7$ vanishes or has a prime divisor $\ell\equiv1\bmod3$ above 7. This already proves that each constant word passes at every length. Pull the state back through $u$ by $y\mapsto y/7+i$, and push it through $v$ by $y\mapsto7(y-i)$. Only split prime divisors of the numerators of $y-j$ can spoil this construction. All numerators are nonzero. The union of exceptional primes across the table is exactly

$$
19,\quad37,\quad127,\quad157,\quad163.
$$

At each exceptional prime start with the full allowed state set, apply $u$, then repeat digit $c$ until the **same set** reappears. At each stage test whether applying $v$ leaves a survivor. Once a set repeats, all future answers repeat. Including both ends, every test is periodic by length 118. The Boolean answers then have periods dividing 3, even when the sets themselves have longer periods.

At $n\ge118$ the surviving combinations are precisely

| Middle | Allowed ends |
|---|---|
| 1 | Empty prefix, suffix empty, 3 or 5 |
| 2 | Any listed prefix with empty suffix |
| 2 | Suffix 4 with prefix empty or 1, also prefix 21 when $n\equiv0\bmod3$, also prefix 3 when $n\not\equiv2\bmod3$ |
| 3 | Any listed prefix with empty suffix |

Include the reflected 1 and 2 families as before. Counting gives 27, 25 and 23. At lengths 40 through 117 even the necessary table alone bounds the count by $2(4+12)+5=37$.

## Appending fives

For the five middle-3 words, use $y=7/2$ throughout the central run. When there is an initial digit $i$, its preimage is $i+1/2$, which avoids indices 0 through 7 at every split prime above 7 since $2i+1-2j$ is odd and has absolute value at most 11. Switching to $5/2$ then works indefinitely. In fact every finite centered continuation after that first seven-to-seven choice passes, starting from this same construction.

For the remaining templates the next table lists direct obstructions. Start from all allowed states **ignoring the prefix**. Apply the listed repetitions, suffix and fives. The result is empty. Extra repetitions cannot help, because the images of the full set under repeated use of one digit are nested.

| Middle | Suffix | Repetitions sufficient | Fives sufficient | Obstruction |
|---|---|---:|---:|---:|
| 1 | – | 22 | 1 | 61 |
| 1 | 3 | 2 | 1 | 13 |
| 1 | 32 | 1 | 1 | 13 |
| 1 | 5 | 299 | 1 | 919 |
| 1 | 5 | 2 | 2 | 19 |
| 2 | – | 2 | 1 | 13 |
| 2 | 4 | 2 | 1 | 19 |
| 2 | 43 | 8 | 1 | 37 |

The sole extra family with one subsequent five is $[1]5$ and its reflection. At $y_*=7/6$ the suffix gives $-161/6$, then the switch gives $-895/6$. The only exceptional primes including the suffix are 37, 907 and 919. At all three a state survives 298 repetitions, suffix 5 and a single fivefold round. By nesting, so does every shorter constant block. Since $n$ includes the suffix digit this proves the cutoff at 300.

## From divisibility to genuine prime rows

Every obstruction used above has prime at most 919. To avoid confusing equality with compositeness, [routes.py](routes.py) checks all starts with lesser prime $7<p\le919$ by trial division. Writing $q=p+6d$, the identity $4p=t^2+3(d-2)^2$ gives the finite ranges used in the code. Of 115 parameter pairs with both parents prime, only $(43,61)$ passes the first sevenfold round. No adjacent pair there succeeds in the second. With both initial primes above 919, every later interior norm also exceeds 919 because $|mX+iW|\ge m|X|-i\sqrt{12}>|X|$ for $1\le i<m$ and $|X|>\sqrt{12}$, using the norm metric. Thus the local upper bounds apply to genuine routes as well.

Finally suppose a single starting pair could continue indefinitely. Once a five occurs, only centered fives can follow. If there are only sevens, the overlapping-window result makes all choices after the first two constant, since any later digit is interior to a sufficiently long prefix. In either case eventually the left endpoint evolves by $X\mapsto mX+iW$ for fixed $m,i$. Choose its current prime $p=N(X)>7$. After $p-1$ steps the coefficient $m^{p-1}$ is 1 modulo $p$ and the geometric sum $(m^{p-1}-1)/(m-1)$ is zero modulo $p$. The endpoint therefore returns to $X$ modulo $p$ while its norm has strictly increased. Its norm is composite, a contradiction. This does not bound the number of successful rounds uniformly over different starting pairs.

Run `python -B routes.py` with Python 3.10 or later and assertions enabled. The finite checks use only the standard library.

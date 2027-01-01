# How many routes remain across both scales?

For $L$ rounds count every choice of stretches and adjacent pairs passing the local tests of [ROUTES.md](ROUTES.md), allowing either or both scales. Count orientations separately. Before testing, the two first stretches and the choices of intermediate pairs give $2\cdot8^{L-1}$ routes. Each intermediate scale contributes three possible pairs at 5× or five at 7×, and the last scale has no subsequent pair to choose.

**Exact count.** For $L\ge302$ the number passing all local tests is

$$
A(L)=5L+
\begin{cases}
17 & L\equiv0\pmod3,\\
21 & L\equiv1\pmod3,\\
19 & L\equiv2\pmod3.
\end{cases}
$$

For $119\le L\le301$, add two to this formula. In particular $A(L+3)=A(L)+15$ from 302 onward. At 1,000 rounds exactly 5,021 routes avoid every fixed prime obstruction. The count is an upper bound on realizable all-prime routes. Attainment on shortest edges is open. For the [variable-step version](DILATION.md), Kai's theorem supplies the separate existence argument. See also the [common-edge maximum](COEXIST.md).

## The short sevenfold prefixes

Consider $n+1$ sevenfold rounds with $n$ choices, then $b$ fivefold rounds. The pair directly before every five is forced to be central. We need the following remaining case of the route classification. **When $0\le n\le39$ and $b\ge29$,** the complete list is

* the empty word for $n=0$,
* any digit followed by $n-1$ copies of 3 for $n\ge1$,
* the two additional words 11 and 55 for $n=2$.

For necessity, start with the empty word and prepend each possible digit to each surviving word. A passing word must have a passing suffix with the same number of subsequent fives. Use the index recurrence in [ROUTES.md](ROUTES.md) with $b=29$ and just the primes $13,19,31,37,43,61,67,73$. The finite induction in [total.py](total.py) gives precisely the listed words at every length through 39. Appending further fives can only eliminate candidates.

For sufficiency, the empty and centered-tail cases follow from the central forbidden index $7/2$ on the last sevenfold round and $5/2$ on all subsequent fives. Before a single arbitrary digit $i$, start at $i+1/2$. These rational states avoid all forbidden indices modulo every split prime above 7.

For the word 11, the corresponding indices for the three sevenfold rounds are $17/14,3/2,7/2$. The first index can equal $j$ for $0\le j\le7$ modulo a split prime above 7 only if that prime divides $17-14j$. The only possibilities are 13 and 67. Use the following alternative starting states at those primes.

| Prime | Sevenfold indices | First fivefold index | Period under $z\mapsto5(z-2)$ |
|---:|---|---:|---:|
| 13 | 12, 12, 12 | 6 | 4 |
| 67 | 9, 56, 50 | 34 | 22 |

Every value in each fivefold orbit exceeds 5 in least nonnegative residues, as checked in [total.py](total.py). The state returns to its initial value, so any number of fives is possible locally. Reflection gives the same conclusion for 55. All other primes are covered by the general argument in [ROUTES.md](ROUTES.md).

## Summing the cases

Apart from the single all-five route, every locally allowed route consists of $n+1$ sevens followed by $b=L-1-n$ fives. The all-five route passes by taking the fixed forbidden index $5/2$ at every split prime at least 7 and using the usual nonsplit and small-prime choices.

For $L\ge119$, the short cases above all have $b\ge29$. For $40\le n\le L-2$, the long-word result gives five possibilities except when $b=1$ and $n\le299$, which adds two. Finally pure sevens give $C(L-1)$, where $C(n)$ cycles through 27, 25 and 23 for $n\bmod3=0,1,2$. Thus

$$
A(L)=1+1+5(L-2)+2+2\mathbf1_{L\le301}+C(L-1).
$$

The first two units count all fives and the empty sevenfold word. The next term counts five possibilities at each $1\le n\le L-2$. The extra two without a cutoff are the words 11 and 55. This proves the formula at every stated depth.

The checks use Python 3.10 or later and only the standard library. Run `python -B routes.py` and `python -B total.py` in this folder.

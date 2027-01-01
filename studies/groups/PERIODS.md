# Which patterns can give the same totals?

The two filters in [the sharp length result](UNIQUE.md) have an additional property. **Every ambiguity comes from exchanging complete repeating classes.** This gives a short proof of the prime thresholds without searching through candidate differences.

Let $U_m(z)=1+z+\cdots+z^{m-1}$. At position $i$ the measured total is $\sum_{j=0}^d w_jx_{i+j}$ for $W(z)=\sum_{j=0}^d w_j z^j$. Use every window fitting inside the binary record $x_0,\ldots,x_{L-1}$.

| Filter | Periods to check | Length sufficient for the proof below |
|---|---|---:|
| $U_4^2 U_3 U_5$ (13 weights) | 3, 4, 5 | 24 |
| $U_4 U_3 U_2$ (7 weights) | 3, 4 | 13 |

At the given lengths or longer, another binary record gives identical totals **if and only if**, for some listed period $m$, one class of indices modulo $m$ contains only ones and another contains only zeros. The lengths in this table are convenient sufficient bounds for the proof, without any claim of optimality.

The easy direction follows directly. Swap the two classes. Their difference is a periodic word with zero sum over a period. The factor $U_m$ annihilates it. Every window retains its total.

## Counting the alternatives

At these lengths there can be at most one period with both kinds of constant classes. Otherwise an all-one class for one period intersects an all-zero class for the other by the Chinese remainder theorem. Each pair product is at most the record length.

If such a period exists, let $a$ count its all-one classes and $b$ its all-zero classes. There are exactly $\binom{a+b}{a}$ compatible words, including the original. Indeed, the proof below shows every nonzero difference lives on a single listed period and has zero sum over that period. Only constant classes can change, and the number of classes changed in each direction must be equal. Conversely, choosing any $a$ of those $a+b$ classes to carry ones preserves the totals. There are two solutions for the 34 slots starting at 24,007, and three for the 27 slots starting at 143,371.

## The forced zeros and the sharp threshold

Suppose a set of slots is known to be zero in the true word, with no restriction on the alternative. At these lengths uniqueness is guaranteed for **every** such word precisely when the set hits every residue class for every listed period. If a class is missed, put ones exactly in it and swap to another class. Conversely, if every class is hit, an all-one class is impossible. As a consequence, the smallest number of well-placed forced zeros is the largest listed period $M$. Any $M$ consecutive positions suffice.

Now suppose $x_{r+hk}=0$ at all such positions, where $h$ is coprime to each listed period and $0\le r<h$. If $L\ge r+(M-1)h+1$, at least $M$ forced zeros occur. They visit every residue class for each listed period. An all-one class is impossible, so the answer is unique whenever the table's length bound also holds.

For binary records subject only to those forced zeros, the threshold is sharp when it reaches the table's bound. At length $r+(M-1)h$ just one class modulo $M$ has missed the forced zeros. Put ones exactly in that class and swap them to another class. Both words fit the measurements. Only the true word must obey the forced zeros.

For prime marks in any positive progression starting above 7 whose step is coprime to 7, the multiples of 7 give $h=7$. The upper bounds become $29+r$ for 13 weights and $22+r$ for seven. The [specific prime witnesses](UNIQUE.md) prove necessity for step 60. The general binary construction alone implies no existence theorem about runs of primes.

## Why these are the only ambiguities

Let $u=x-y$ be the difference of two records with equal totals. Its values lie in $\{-1,0,1\}$. Writing $E$ for forward shift, the equalities are $W(E)u=0$ wherever the window fits. Since $W$ is monic with nonzero constant coefficient, the record extends uniquely to a solution on all integer indices once its length is at least the order of the recurrence, as it is here. The ternary bound is used **only on the original record**.

For the 13 weights write

$$
u_i=A_i+B_i+C_i+iD_i
$$

where $A,B,C,D$ have periods $3,4,5,4$ respectively and each sums to zero over a period. These are real sequences. Indeed the roots of $U_m$ are the nontrivial $m$th roots of unity. Roots for coprime periods are disjoint. The modes $\lambda^i$ for each root and $i\lambda^i$ for each double root solve the recurrence and are independent. They span since their count equals the order of the recurrence. Equivalently, independence follows by applying all factors $E-\mu$ with their multiplicities except those belonging to one root, which isolates that root's terms.

**Step 1. The growing part vanishes.** Write $\Delta_s u_i=u_{i+s}-u_i$. For each $k=0,1,2,3$,

$$
\sum_{i=k}^{k+14}\Delta_4 u_i=-4D_{k+3}.
$$

The $A,C$ differences sum to zero over 15 positions. $B$ cancels, and the $D$ contribution is four times the sum of 15 consecutive values of a zero-mean period-four sequence. Thus every $4D_i$ is an integer. If $D$ is nonzero there are two classes modulo 4 where its values differ by at least $1/2$, one positive and one negative.

Now $\Delta_{12}u_i=C_{i+12}-C_i+12D_i$ for $i=0,\ldots,11$. Each class modulo 4 occurs three times, at three different residues modulo 5. Two sets of three residues among five must overlap. Take one index from each of the two classes with the same residue modulo 5. Their two differences differ by at least 6. This is impossible since each is between $-2$ and 2. Therefore $D=0$.

**Step 2. The periodic parts are integers.** The differences $\Delta_{20}u$, $\Delta_{15}u$ and $\Delta_{12}u$ isolate the differences of $A$, $B$ and $C$ respectively. In each case the shift is coprime to the remaining period, and all starting residues occur. Hence each component has integer differences between any two values. Each has zero mean, so its entries have denominator dividing its period. Since $A_i+B_i+C_i$ is integral and 3, 4 and 5 are pairwise coprime, all entries are integers.

**Step 3. Two nonzero parts cannot coexist.** If $A$ is nonzero it has a value at least 1. At eight consecutive occurrences of that residue in steps of 3 we have $B_i+C_i\le0$. On this subsequence the two periods are still 4 and 5 and the means are zero. The eight positive coefficients of $U_4 U_5$ give a weighted sum of zero. Thus every one of the eight terms $B_i+C_i$ is zero. Their sum sequence obeys the recurrence with polynomial $U_4 U_5$, of order seven, so it vanishes identically. Two opposite sequences of periods 4 and 5 must be constant, hence both vanish by zero mean. If $A$ is zero, any positive values of $B$ and $C$ would coincide within 20 slots by coprimality, giving $u_i\ge2$. Again at most one part survives.

For the seven weights the same decomposition gives $u_i=A_i+B_i+iD_i$ with zero-mean periods $3,4,2$. Only the root $-1$ is repeated. Summing $\Delta_4 u_i$ for $i=0,1,2$ gives $-4D_3$, so $4D_i$ is integral for both phases. But $\Delta_{12}u_0=12D_0$ lies in $[-2,2]$, forcing $D=0$. Shifts 4 and 3 give integrality of $A,B$ as above. Any two positive entries coincide in the first 12 slots.

In both cases every nonzero difference is therefore a single periodic sequence with zero sum. It must have at least one positive and one negative class. Since both inputs are binary, those are respectively an all-one and an all-zero class in the true word. This proves the criterion.

## A family of filters

The proof extends to any filter with distinct pairwise coprime periods $m_1,\ldots,m_s\ge2$ of the form

$$
W(z)=V(z)\prod_{j=1}^s U_{m_j}(z),\qquad V\mid U_b
$$

for one chosen period $b$ in the list, with real monic $V$ (possibly 1). Write $P=\prod_j m_j$ and $K=P/b$. The same criterion holds with the $m_j$ as the periods to check, provided

$$
L\ge\begin{cases}
P & V=1,\\
\lceil 3/K\rceil P+b & V\ne1.
\end{cases}
$$

The recurrence decomposition consists of a zero-mean periodic part for each $m_j$ and a possible growing part $iD_i$ with $D$ of period $b$ and zero mean. If the growing part is present, sum $\Delta_b u_i$ over $K$ consecutive indices beginning at $k=0,\ldots,b-1$. The ordinary periodic terms cancel. Thus $b\sum_{i=k}^{k+K-1}D_i$ is an integer for each $k$. The requisite $K+2b-1$ slots are available since $K+b-1\le bK=P$. Subtract adjacent sums. This shows that $b(D_{k+K}-D_k)$ is integral, so all $bD_k$ are congruent modulo 1 by coprimality. Their common fractional part gives an integer upon multiplication by either $K$ (the integral window sums) or $b$ (zero mean). Hence every $bD_k$ is an integer.

With $t=\lceil3/K\rceil$, the differences $\Delta_{tP}u_i=tK(bD_i)$ for $0\le i<b$ have magnitude at most 2. Since $tK\ge3$, this gives $D=0$. When $V=1$ the growing part was absent from the start.

Over a full period the Chinese remainder theorem realizes all combinations of residues. Varying a single component proves integral differences, and zero means and pairwise coprimality again give integrality. Positive maxima of all nonzero parts occur together and cannot add to more than 1. This proves the criterion.

The sufficient length for this larger family can be conservative. The shorter arguments above are what make the threshold applicable at spacing seven.

## Independent finite checks

Run [periods.py](periods.py) with ordinary Python, without optimization. It enumerates ternary differences separately from the hand argument. It finds that the stronger property “every nonzero difference is a single balanced periodic word” already holds at 19 slots for the 13 weights (74 nonzero possibilities) and 11 slots for the seven weights (24). In each case a shorter record by one slot still admits a difference outside this list. A longer record is forced to extend the same periodic pattern by the recurrence. These shorter enumeration thresholds concern the form of individual differences. The counting argument above uses the more conservative lengths in the opening table.

The script also checks all 8,192 binary records of length 13 for the seven weights by grouping them according to their full tuples of totals, the two prime examples, and several other products of filters. These checks use integers throughout. No claim of historical priority is made.

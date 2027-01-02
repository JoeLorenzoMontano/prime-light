# Why the earlier search missed valid starts

The original search used exact tests through coordinate radius 3,360. Above that radius its fast screen could reject real primes. The archived witnesses still establish successful starts once verified independently. Their radii are upper bounds until a corrected search checks the smaller boxes.

## The last square matters

For a prime reading $n>7$, write $n-1=2^s d$ with $d$ odd. For each base $b$ in $2,3,5$ the screen first accepted $b^d=1$ or $-1$ modulo $n$. Otherwise it squared up to $s-1$ times looking for $-1$. The old code rejected when the loop index reached $s$, even when its **last square** had just reached $-1$. For $n=13$ and $b=2$, the first value is $2^3=8$ and the last square is $64\equiv-1\pmod{13}$. The correct check inspects the value after the loop.

If $s=1$, the initial test accepts every prime by Fermat's little theorem. If $s\ge2$, the last square is $b^{(n-1)/2}$. By Euler's criterion it is $-1$ exactly when $b$ is a quadratic nonresidue. In that case the sequence cannot have reached $1$ or $-1$ earlier, since the next square would be $1$ forever. Otherwise the sequence either began at $1$ or reached $-1$ earlier. Thus for $n\equiv1\pmod4$ the old screen required all three bases to be quadratic residues.

A prime of the form $X^2+3Y^2$ above 7 is $1\pmod6$. For these primes the residue rules for 2, 3 and 5 reduce the old acceptance condition to

- $n\equiv3\pmod4$, or
- $n\equiv1\pmod8$ and $n\equiv\pm1\pmod5$.

In the second case $n\equiv1\pmod{12}$ already makes 3 a quadratic residue.

## Measuring the effect

For each step $(c,d)$ with $h=c^2+3d^2$ coprime to 40, enumerate all midpoint pairs $(a,b)$ modulo 40. Of the 1,600 pairs, 736 give ten readings coprime to 40. The table counts how many also pass the condition above at every position. The independent restriction $3\nmid a$ gives the same multiplier to both counts.

| Scale modulo 40 | Retained classes | Fraction |
|---|---:|---:|
| 3, 7, 23, 27 | 408 of 736 | 55.43% |
| Other classes coprime to 40 | 368 of 736 | 50.00% |

All 768 allowed step classes were checked. These are exact residue counts. They do not tell us how many actual prime patterns the search missed or determine the distribution of first hits.

In the archived tables, **all 2,469** witnesses above radius 3,360 meet the old condition. Among 86 witnesses from the exact seed search, **46** would have been rejected. This comparison excludes the separate scale-7 example. The same screening defect appeared in the original fourteen-reading search. The counts above refer only to ten readings.

Run `python3 filter_audit.py` from this directory with NumPy installed. Use `--original PATH --fresh PATH` to select the archived tables when comparing revisions. The script classifies rows by residue and leaves primality and minimum checks to separate programs.

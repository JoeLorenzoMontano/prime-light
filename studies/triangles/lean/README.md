# Divisor sums and the gap between factors

[DivisorSignal.lean](DivisorSignal.lean) checks what can be read from the exact sum σ(n) of the positive divisors of a natural number n ≥ 2. It defines σ by adding each divisor once from 1 through n. A prime is an integer n ≥ 2 whose only positive divisors are 1 and n.

Removing the two end terms leaves **g = σ(n) − (n + 1)**. For example, the divisors of 15 are 1, 3, 5 and 15. The two middle terms give g = 8, so g² = 64 = 4 × 15 + 4.

| Statement checked in Lean | Theorem |
| --- | --- |
| σ(n) = n + 1 iff n is prime | `sigma_prime_iff` |
| g = 0 iff n is prime | `gap_zero_iff` |
| For composite n, g² ≥ n | `gap_bound` |
| g² = n iff n is the square of a prime | `gap_eq_iff` |
| For n = ab with 2 ≤ a < b, g² ≥ 4n + (b − a)² | `separation` |
| For composite n other than prime squares, g² > 4n | `other_composites` |
| For distinct primes a < b, g(ab) = a + b | `semiprime_gap` |
| For odd composite n other than prime squares, g² ≥ 4n + 4 | `odd_bound` |
| For odd n, g² = 4n + 4 iff n is the product of twin primes | `twin_iff` |

## Why the last two statements hold

Every composite other than a prime square has an unequal factor pair 2 ≤ a < b. Even if the first factorization is n = a² with a composite, we can write a = cd with c, d ≥ 2 and then n = c × (da). Both unequal factors contribute to g, so

$$
g^2 \ge (a+b)^2 = 4n + (b-a)^2.
$$

For odd n both factors are odd, so their difference is at least two. Equality at 4n + 4 forces b = a + 2 and leaves no room in g for any extra divisor. If either factor were composite, its smaller nontrivial factor would be at most (a + 2)/2 < a. This extra divisor would make the inequality strict. Conversely, a product of twin primes has precisely those two middle divisors.

## Run the proof

From the repository root with Lean 4.19.0 on PATH, run

```sh
lean studies/triangles/lean/DivisorSignal.lean
```

The file imports only Lean's standard library. It includes exact examples for 13, 25, 15 and 21. The final `#print axioms` commands show the dependencies of the main theorems. Checking with Lean 4.19.0 returned only `propext`, `Classical.choice` and `Quot.sound` across those lists.

The formal proof starts from the divisor sum. Relating a wave coefficient to this sum requires a separate identity. The file makes no claim about numerical reconstruction, physical measurements, or the infinitude of twin primes.

See also [the separate Lean proof for the three-mode and 81-mode signs](CANCELLATION.md).

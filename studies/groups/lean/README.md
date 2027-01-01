# Lean verification of prime group recovery

All three files were checked with Lean 4.19.0 using the standard library. From the repository root run

```sh
lean studies/groups/lean/PrimeLight.lean
lean -s 131072 studies/groups/lean/Diff6.lean
lean -s 131072 studies/groups/lean/Diff12.lean
```

If you use Elan with the version installed, the equivalent commands are

```sh
elan run leanprover/lean4:v4.19.0 lean studies/groups/lean/PrimeLight.lean
elan run leanprover/lean4:v4.19.0 lean -s 131072 studies/groups/lean/Diff6.lean
elan run leanprover/lean4:v4.19.0 lean -s 131072 studies/groups/lean/Diff12.lean
```

The two difference files use a larger Lean thread stack. All three files print the axiom dependencies of their main results. The trust assumptions differ.

## General upper bounds via modular differences

| File | Weights | Slots | Readings | Modulus |
| --- | ---: | ---: | ---: | ---: |
| [Diff6.lean](Diff6.lean) | 7 | 28 | 22 | 32 |
| [Diff12.lean](Diff12.lean) | 13 | 35 | 23 | 128 |

The two general theorems concern the **difference** between a genuine binary word and any competing binary word. They check the finite implication below for all inputs by bit-vector reasoning. Here is the arithmetic that connects that implication to primes.

1. For integers in steps of 60 starting above 7 there is one residue class of indices modulo 7 for which every number is divisible by 7. This follows because 60 is invertible modulo 7. Those numbers are strictly larger than 7, so their prime indicators are zero.
2. Write $x_i$ for the true prime indicator and $y_i$ for the competing bit. Set $u_i=x_i-y_i$ modulo the modulus in the table. Each $u_i$ is 0, 1 or −1. On the forced class $u_i$ cannot be 1. There is no restriction on the competing bits beyond being binary.
3. If each pair of weighted readings agrees, subtract the two sums and reduce modulo the stated modulus. Each resulting weighted sum of $u_i$ is zero. In fact, agreement modulo that modulus alone suffices.
4. The Lean theorems `Difference6.unique` and `Difference12.unique` establish that these ternary, forced-class and weighted-sum conditions imply every $u_i=0$. Since the modulus exceeds one, two binary digits that agree modulo it must be equal.

For the 13 weights the maximum over unrestricted binary inputs is 240. Uniqueness survives keeping only its residue modulo 128. For the seven weights the corresponding maximum is 24, so keeping a residue modulo 32 preserves each reading in full. Neither theorem asserts that its modulus is minimal.

**Trust boundary.** Both difference files use `bv_decide` with an external SAT solver and native reduction for proof checking. Lean reports `[propext, Classical.choice, Lean.ofReduceBool, Quot.sound]`. The presence of `Lean.ofReduceBool` adds trust in the native evaluation path. The formal statements start at the difference equations. The number-theoretic reduction in steps 1–3 above is supplied in prose. The [independent Python check](../unique.py) uses exact integers and also covers the shorter phase-specific lengths.

## The sharp 24,007 example

[PrimeLight.lean](PrimeLight.lean) uses the ordinary kernel-checked decision procedure for concrete arithmetic and the Omega tactic for integer deductions. Its main theorem reports `[propext, Classical.choice, Quot.sound]`, without the native reduction axiom.

### What is checked

- **Primality.** The definition requires an integer at least two and excludes factorizations with both factors at least two. The theorem `trial_correct` proves that testing divisors from 2 through 161 decides this property for integers strictly between 161 and 162². The theorems `bit_correct` and `actual_is_computed` certify the 35 entries starting at 24,007 in steps of 60.
- **Ambiguity.** The theorem `ambiguous` exhibits two different 34-bit words with identical 22 readings. The theorems `last_readings` and `obstruction` show that the next actual reading is 66 and that the competitor can only give 67 or 68.
- **Uniqueness for this start.** The theorem `unique35` excludes *every* competing binary assignment for these 23 readings. It requires no prior knowledge of the first 12 bits.
- **Propagation for any start.** The theorem `propagate` proves that if two candidate sequences have the same initial 12 slots and the same readings, all subsequent slots covered by those readings agree.

### How the uniqueness certificate works

Weight the 23 readings by the signed integers in `certificate`. Expand this expression back into the 35 slots. Each true prime position has a strictly positive coefficient and each composite position has a strictly negative coefficient. The positive coefficients sum to 353.

The true readings give exactly 353. No binary word can score more. Any change to any slot would reduce the score by at least one. Therefore every word with those readings has to match the true pattern. Linear programming helped find the coefficients. Lean checks the identity and the implication using integer arithmetic, independently of the optimizer.

The [full argument](../UNIQUE.md) distinguishes worst-case uniqueness from phase-specific bounds. These Lean files do not formalize the spectral measurements, noisy simulations or asymptotic arguments.

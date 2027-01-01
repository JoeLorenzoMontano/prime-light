# Exact cancellation for numbers congruent to 2 modulo 3

[ThreeModes.lean](ThreeModes.lean) uses Lean 4.19.0 and its standard library. From this directory run

```sh
lean -DwarningAsError=true ThreeModes.lean
```

For nonnegative mode indices $a,b,c,d$, put $T_k=k(k+1)/2$. The premise is $T_a+T_b+T_c+T_d=j$ and $m=2j+1$. Mark a mode if $3$ divides its odd coordinate $2k+1$. Repeated modes count separately.

| Checked theorem | Meaning |
|---|---|
| `tri_mod` | $T_k$ modulo three is precisely the mark indicator. |
| `two_marks` | If $m$ is 2 modulo three, exactly two coordinates are marked. |
| `zero_or_three_marks` | If $m$ is 1 modulo three, zero or three coordinates are marked. |
| `sign81_eq_sign3` | At $m$ congruent to 2, both adaptive rules give the same sign on each contributing mode. |
| `balanced3`, `balanced81` | At $m$ congruent to 2, the four signs sum to zero under either rule. |

The adaptive sign uses $r_k=4m-(2k+1)^2$. On a contributing mode this subtraction is exact since $(2k+1)^2=8T_k+1$ and $2T_k+1\le m$. The period-three rule gives $+1$ when $r_k$ is 1 modulo 3 and $-1$ otherwise. The period-81 rule adds two positive cases, 18 modulo 27 and 0 modulo 81. At $m$ congruent to 2, the residual is always 1 or 2 modulo 3, excluding both extra cases.

With every phase equal to its sign times a common angle, the four phases therefore cancel on each contributing quartet. Lean checks the integer sign statement. Its interpretation as a complex phase product of one is separate. The argument uses no primality assumption and establishes no prime prediction.

The file contains no proof placeholders or added axioms. Lean's dependency reports list only `propext`, `Quot.sound` and `Classical.choice` across the main results.

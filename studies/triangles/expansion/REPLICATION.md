# Fivefold replication · frozen after the first forward test

In the [original forecast](https://github.com/JoeLorenzoMontano/prime-light/commit/118d1fe94ef7c7ecfedee204404c273417e7aa49), sevenfold expansion gave 16 complete lines versus 16.78926 predicted. Fivefold expansion gave 125 versus 100.97012. We chose this follow-up after seeing those counts. The two original observations are archived in [summary.json](summary.json).

Use **only** the number of simultaneous primes at all six positions (the two parents and four interior points at 5×) with $100{,}000{,}000<t\le1{,}000{,}000{,}000$, $3\le d\le100$, and the same parameter rules as in [PLAN.md](PLAN.md). Use the unchanged finite-range model, no adjustment for the initial excess. [repeat_model.py](repeat_model.py) gives **583.23637** complete lines. For comparison a persistent proportional increase of the earlier magnitude would yield about 722. We will report the observed count and relative difference. Neither benchmark is a confidence interval.

This test is recorded before its enumerator runs. For all 5× successes, both d and t must be 0 modulo 7. Use this restriction to speed up the search. Cross-check the optimized code against the 125 earlier pairs and test each new result independently. The separate targeted examples use $d>100$ and are outside both experiments.

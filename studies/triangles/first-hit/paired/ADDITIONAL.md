# Additional diagnostic fixed during the scan

The [original plan](PLAN.md) and forecasts were committed before enumeration. This secondary comparison was selected **after** launching the paired search and **before** inspecting any paired hit counts, positions or summaries. The search was still running. This is a separate timing record and does not change either primary diagnostic.

An exploratory comparison of the three earlier rate studies suggested fewer additional starts after the first hit on each occupied scale. Test whether that direction repeats on these 4,480 new scales. Use the full box, the 64-node forecast and no fitted parameters. Report coverage against its summed prediction and, separately, the number of extra starts conditional on exactly which scales had hits.

Under the independent Poisson reference with means $\lambda_i$ and $p_i=1-e^{-\lambda_i}$, set $m_i=\lambda_i/p_i$. Sum $X_i-1$ on the occupied scales and compare to the sum of $m_i-1$ on those same scales, in units of the square root of their summed variances $m_i(1-m_i e^{-\lambda_i})$. Report the signed deviation with the same absolute two-deviation flag as before. Also display the variance and mean per band. Keep earlier and paired results separate. The first-hit law alone does not require this extra prediction.

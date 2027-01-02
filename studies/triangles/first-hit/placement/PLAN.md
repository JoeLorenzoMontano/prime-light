# Fresh conditional-placement test

Fixed before generating or inspecting outcomes. The forecast study found 1,899 covered scales against 1,933.19 after conditioning on its actual hit total. Test whether the deficit recurs in an independent sample from the same band, with the same geometry, radius and screening pipeline.

Use 1,024 new eligible prime steps in (2^40, 2^42], radius 190,000, seed 20270102000117. Exclude all scales excluded in forecast/plan.py and every scale selected for that forecast. The sample uses the same uniform positive lattice-point rejection method. The job digest is recorded before the scan.

Primary statistic: number U of scales with a complete ten-prime row, conditional on the observed total K of hits and the cube-root+997 starting capacities A_h. Under the reference draw K spots uniformly without replacement from all initial rows. Use 19,999 simulated allocations, seed 20270102000118, and inclusive lower-tail plus-one probability (1 + number U_sim <= U_actual)/20,000. Reject the specified random placement reference in the deficit direction at 0.05. This is a finite model diagnostic, not an independent sample of random primes or proof of dependence in the asymptotic law. The sample has less power than the earlier 3,072-scale exploratory comparison.

Secondary descriptive statistics: exact reference mean and SD of coverage and ordered pair counts; actual mean and pair count; stage-wise conditional uniform placement diagnostic on the eight existing stage endpoints. The latter are exploratory and correlated. No post-hoc changes to primary test. Report even if null is not rejected.

Use the original forecast scanner and exact integer exponent collector, checking all complete witnesses by direct norm calculation and primality, and check the finite combinatorial bound separately in Lean. No claim of scan completeness from witness verification alone.

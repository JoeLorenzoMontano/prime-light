# Fixed three-mode test

The detector strength alone tracked residue geometry in matched controls. Test the smaller signed difference found in PHASE.md, where it equals the eta coefficient at indices 1 modulo 6. Use a target-independent period-three pattern.

* Generate N0 and N3 (ordered quartet counts with zero or three positive signs) by Fourier convolution on the fixed triangular spectrum, without prime labels.
* Before grading, fix the trace statistic N0−2N3 and the rescaling 1/(2√m). Compare the first half of 3 to 12,000,001 with the upper half (past all previous matched-control targets).
* Check every split prime against the lattice rule and check every prime square in the range against the weight-two recurrence. Compare the empirical distribution and the arcsine CDF using their maximum absolute separation. Report the number of same-class composites that pass the necessary prime size and nonvanishing test. No independence assumption.
* This is a computational demonstration of established modular form results, with an exploratory detector interpretation. The cutoffs were chosen for transform efficiency, with no statistical preregistration.

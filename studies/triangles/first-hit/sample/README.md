# Replaying the original study

Use a working copy of the archive. Run from this sample directory on Linux with Python 3.12, NumPy, SymPy and a C++17 compiler with OpenMP and unsigned 128-bit arithmetic. The study used Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. Keep assertions enabled. The fixed.sha256 covers the sample, design and forecasts recorded before the search. It is an internal consistency record without an external timestamp.

~~~bash
sha256sum -c fixed.sha256
python3 -B analyze.py
python3 -B spread.py
python3 -B correction.py
(cd verification && sha256sum -c inputs.sha256 && bash run.sh && bash middle.sh)
~~~

To regenerate the bounded search, use the existing inputs and compare the resulting rows. Different valid choices in a tie have the same radius.

~~~bash
g++ -std=c++17 -O3 -fopenmp scan.cpp -o scan
python3 -B jobs.py | OMP_NUM_THREADS=8 ./scan | LC_ALL=C sort -k1,1n -k2,2n -k3,3n > replay.txt
cmp first.txt replay.txt
~~~

To regenerate the sample and forecasts in a separate directory, copy design.py and intensity.py there and run design.py. Only the constant and pattern helpers of the older intensity.py are imported. Floating-point last digits may vary by environment.

Files bands.txt and first.txt have no headers. The columns are respectively (j,h,c,d) and (j,h,k,limit,a,b). A zero coordinate pair in first.txt means no hit through the limit. Other pairs are actual witnesses. The radius is max(a,abs(b)). The first search checks possible small prime labels separately before applying modular sieves. Its three strong probable-prime bases are for rejection only. analyze.py confirms the witnesses with exact integer arithmetic, SymPy isprime below 2^64 and a second computation from the two preceding central labels. The alternate negative enumeration is documented in the [verification notes](verification/README.md).

In results.csv the rank is the one-based lower endpoint used for the reference interval. The upper rank is n+1−rank. We use an equal-tail binomial reference for the median with no multiplicity correction or finite-population correction. The sample is drawn without replacement, and radii are discrete. The reference intervals do not measure uncertainty in the conjecture. Spread and correction are exploratory. Their integer cutoffs use the floor of the unrounded forecasts times the stated multiplier. The correction program tests the directional expansion only when the upper bound on the modulus of every expansion variable is below 0.15. All radius forecasts concern the complete sample in each range.

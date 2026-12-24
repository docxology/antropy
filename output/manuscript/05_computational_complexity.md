# Computational complexity and resources {#sec:cost}

For $n$ local templates with $q$ components, explicit extraction requires
$O(nq)$ component work and storage. Exhaustive pair comparison contributes
$O(n^2q)$ distance-component work. Extending all axes replaces $q$ by
$q^+=\prod_j(m_j+1)$, so native-dimensionality changes feature count as well as
the valid-origin population in [@eq:origins]. Flattening changes both quantities.

The implementation processes bounded pair blocks. This controls workspace but
does not remove quadratic total pair work. Its allocation-free estimator reports
the actual scheduled distance cells, component visits, blocks, origin arrays and
conservative guard bytes for the selected request. Distance work can include
cells later excluded by pair masks; admissible pair counts and computed
distance cells are distinct quantities. Exact scheduled counts, asymptotic size
terms and host runtime observations retain separate interpretations.

Identical scheduled-work rows across radius settings are listed once below;
the complete per-analysis estimates remain in the stored complexity report.

Here flat denotes row-major flattened observations; maximum and histogram denote the distance passes.

\begingroup\small\setlength{\tabcolsep}{8pt}

| Input | Stage | $n$ | $q$ | Pairs | Visits | Guard (B) |
|---|---|---:|---:|---:|---:|---:|
| 6 x 7 x 8 | base native | 120 | 8 | 7140 | 86528 | 695936 |
| 6 x 7 x 8 | extended native | 120 | 27 | 7140 | 292032 | 695936 |
| 6 x 7 x 8 | maximum native | 210 | 8 | 21945 | 226848 | 683056 |
| 6 x 7 x 8 | histogram native | 210 | 8 | 21945 | 226848 | 683056 |
| 6 x 7 x 8 | local native | 210 | 8 | 0 | 0 | 85680 |
| 336 | base flat | 334 | 2 | 55611 | 132232 | 675488 |
| 336 | extended flat | 334 | 3 | 55611 | 198348 | 675488 |
| 10 x 12 | base native | 80 | 4 | 3160 | 21504 | 669056 |
| 10 x 12 | extended native | 80 | 9 | 3160 | 48384 | 669056 |
| 10 x 12 | maximum native | 99 | 4 | 4851 | 30244 | 669328 |
| 10 x 12 | histogram native | 99 | 4 | 4851 | 30244 | 669328 |
| 10 x 12 | local native | 99 | 4 | 0 | 0 | 20592 |
| 120 | base flat | 118 | 2 | 6903 | 20936 | 665120 |
| 120 | extended flat | 118 | 3 | 6903 | 31404 | 665120 |
| 48 | base native | 46 | 2 | 1035 | 4232 | 344864 |
| 48 | extended native | 46 | 3 | 1035 | 6348 | 344864 |
| 48 | maximum native | 47 | 2 | 1081 | 4418 | 363784 |
| 48 | histogram native | 47 | 2 | 1081 | 4418 | 363784 |
| 48 | local native | 47 | 2 | 0 | 0 | 7120 |
| 48 | base flat | 46 | 2 | 1035 | 4232 | 344864 |
| 48 | extended flat | 46 | 3 | 1035 | 6348 | 344864 |

\endgroup

Guard bytes cover the controlled template and pair workspace. Caller-owned
input arrays, file loading, standard-deviation temporaries, allocator overhead,
vendor-library workspaces and process resident memory are outside that bound.
The guard must reject infeasible requests; it is not a measurement of process
RSS or a universal memory guarantee.

## Empirical timing observations

The recorded environment is Python 3.15.2, NumPy 2.5.3, macOS-27.2.1-arm64-arm-64bit-Mach-O, machine arm64. The configured plan uses 1 warmups and 3 measured repetitions per request; block sizes are 16, 64.

| Shape | Block | Median (s) | Sample SD (s) | Visits | Guard (B) |
|---|---|---|---|---|---|
| 4 x 4 x 4 | 16 | 0.000192584 | 2.80758e-05 | 2240 | 16768 |
| 4 x 4 x 4 | 64 | 0.000174084 | 5.30193e-06 | 2240 | 16768 |
| 6 x 6 | 16 | 0.000102666 | 5.82519e-06 | 3328 | 46976 |
| 6 x 6 | 64 | 0.000100833 | 8.47048e-05 | 3328 | 46976 |
| 6 x 6 x 6 | 16 | 0.000854209 | 4.99238e-05 | 89600 | 64512 |
| 6 x 6 x 6 | 64 | 0.000374583 | 1.39124e-05 | 143360 | 678912 |
| 8 x 8 x 8 | 16 | 0.0064095 | 0.000165547 | 875840 | 110720 |
| 8 x 8 x 8 | 64 | 0.00211258 | 1.22276e-05 | 1041600 | 725120 |
| 10 x 10 | 16 | 0.000380375 | 1.67622e-05 | 33280 | 52736 |
| 10 x 10 | 64 | 0.000179 | 6.90509e-06 | 53248 | 667136 |
| 14 x 14 | 16 | 0.0013385 | 0.000221691 | 149760 | 62336 |
| 14 x 14 | 64 | 0.000536708 | 5.0018e-05 | 189696 | 676736 |
| 32 | 16 | 0.000113541 | 8.00895e-06 | 3380 | 46496 |
| 32 | 64 | 7.325e-05 | 4.24989e-06 | 4500 | 149536 |
| 64 | 16 | 0.000226125 | 4.2342e-06 | 12020 | 48032 |
| 64 | 64 | 9.8375e-05 | 2.09271e-06 | 19220 | 622112 |
| 96 | 16 | 0.000416834 | 0.000147172 | 25780 | 49568 |
| 96 | 64 | 0.000170709 | 1.43456e-05 | 34580 | 663968 |

![Measured runtime and configured deterministic work estimates. Host timings are diagnostic observations; exact scheduled counts and asymptotic terms have separate interpretations.](../../output/study/figures/cost-scaling.png){#fig:cost width=100%}

Timings are observed on the recorded environment and inputs. They do not prove
an asymptotic theorem or promise portable latency. Block size can change
workspace, call scheduling and runtime without changing the mathematical pair
population or estimator value. Numerical validity, analytical cost and measured
runtime are therefore checked and reported independently.

# KS-36 results, 2026-12-13

Protocol: `../ks36-protocol-2026-12-13.md`, committed before the run.

## Run log

The first run was stopped before any count was printed, so no outcome had been seen. It was stopped because its lookup (`np.isin`, which re-sorts the table for every x) would have taken hours. The lookup was replaced by `np.searchsorted` on the sorted table. The definition of the count did not change, and the second run finished in 4 minutes.

## Counts

| k | primes | N (z ≤ 10¹⁰) | N (z ≤ 10¹¹) | S-units ≤ 10¹⁰ | best abc quality |
|---|---|---|---|---|---|
| 2 | 2, 3 | 4 | 4 | 376 | 1 + 8 = 9 (1.23) |
| 3 | …, 5 | 17 | 17 | 2 053 | 3 + 125 = 128 (1.43) |
| 4 | …, 7 | 63 | 63 | 7 575 | 1 + 4374 = 4375 (1.57) |
| 5 | …, 11 | 190 | 190 | 20 193 | 1 + 4374 = 4375 (1.57) |
| 6 | …, 13 | 545 | 545 | 45 914 | 1 + 4374 = 4375 (1.57) |

## Predictions

| | Prediction | Result | Verdict |
|---|---|---|---|
| Gate | {2,3}: four sums; {2,3,5} up to 10⁹: 17 | exact | passed |
| P1 | slope of log N(k) ≤ 2 | 1.22 | held |
| P2 | log N(k) indistinguishable from linear (\|c₂\| ≤ 3 SE) | c₂ = −0.071, SE 0.0073 | **refuted** |
| Sensitivity | N changes ≤ 5 % from 10¹⁰ to 10¹¹ | 0 % for every k | not bound-dependent |

## Reading

- The additive axis of Figure 11 fills, but ever more slowly. log N(k)/k rises as 0.69, 0.94, 1.04, 1.05, 1.05, so the growth is concave rather than a clean exponential. That is the direction the Erdős–Stewart–Tijdeman lower-bound shape, exp((k/log k)^{1/2}), suggests, and it is far below Evertse's upper bound exp(4k + 6).
- The number of points grows with each prime added. Even so, the additive side gains only about e^{1.05} ≈ 2.9 times as many columns per new prime, while the multiplicative side gains one whole axis. The lopsidedness of Figure 11 widens as primes are added.
- The base rate "linear in k" was refuted by curvature.

## Caveats

- The fit uses five points.
- The counts are very likely in the literature; we did not find a source for them.
- The best quality, 1 + 4374 = 4375 (1.568), is a well-known high-quality abc triple. Its value here is recomputed, not cited.

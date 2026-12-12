# KS-45 results, 2026-12-13

The protocol `../ks45-protocol-2026-12-13.md` was committed before the run. It took one run of 4.6 min.

## Verdicts

| | Required | Result | |
|---|---|---|---|
| G | R² ≥ 0.9 | 0.995 | passed |
| P1 | ∞'s implied position p* ∈ [2, 3] | **p* = 2.65** (S₈) | held |
| P2 | 2 within 2 RMS of the odd-place line | residual 0.021 against 2 × 0.005 = 0.010 | **refuted** |
| replication (S₇, no threshold) | — | p* = 2.83; residual of 2 = 0.030 against RMS 0.0055 | same picture |

CV by place, S₈:

| 2 | ∞ | 3 | 5 | 7 | 11 | 13 | 17 | 19 |
|---|---|---|---|---|---|---|---|---|
| 0.786 | 0.736 | 0.718 | 0.637 | 0.596 | 0.536 | 0.524 | 0.487 | 0.467 |

## Reading

- **∞ falls on the line of the finite places, between 2 and 3, on new data.** This replicates KS-44's post-hoc pattern under preregistration. On this statistic the archimedean place behaves like one more small prime. That is KS-38's "∞ is a prime like any other", seen over ℤ.
- **2 does not fall on the line of the odd places.** It sits about 4 RMS above it, in S₈ and in S₇ alike. KS-44's "2 is just the first point" was wrong.
  - A plain candidate explanation: 2 divides every solution (by parity), so its sample is not selected as the others are. This is not tested here.
- **For the "one or several" question:** on this measure ∞ is not a separate part; it is continuous with the primes. The prime 2 is the place that breaks the pattern, which agrees with KS-25 (Buium's quotient fails exactly at 2). This leans towards "one structure, with a special face at 2", but it rests on one statistic.

## Post-hoc, flagged [S][NK]

The two values of p*, 2.65 and 2.83, bracket e = 2.718. The CV is scale-free and p* does not depend on the base of the logarithm, so this is not simply a unit artefact. But two values from overlapping data are no evidence. "∞ acts like a place of norm e" is recorded as a speculative seed only.

# KS-82 results, 2026-12-15

Protocol: `../ks82-protocol-2026-12-15.md` (committed before the code, 194e20c). Code: `code/tohum82_germe.py`. One run. Band 40; windows 6, 8, 10, 12 and log 10⁶.

**Outcome: both gates passed; P1, P2, P3 and P6 held; P4 and P5 failed. The form detects a uniform stretch of the primes at first order and very sharply: at the full window −λ_min = 850·|η|, so a stretch of about one part in 10⁹ already exceeds the instrument's tolerance. The growth with the window is slower than I predicted when taken over all five windows, and is not one law.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | η = 0 reproduces KS-55's λ_min at every window to 10⁻⁹ | reproduced | passed |
| G2 | the code's masses at η = 0 equal the instrument's | equal | passed |

## Arm A and arm C: the full window

| \|η\| | λ_min, stretched (+η) | λ_min, compressed (−η) | −λ_min / \|η\| (stretched) | λ_min, pure translation (+η) |
|---|---|---|---|---|
| 10^-8 | -8.138e-06 | -8.334e-06 | 814 | -4.405e-06 |
| 10^-7 | -8.238e-05 | -8.494e-05 | 824 | -4.452e-05 |
| 10^-6 | -8.401e-04 | -8.623e-04 | 840 | -4.539e-04 |
| 10^-5 | -8.524e-03 | -8.799e-03 | 852 | -4.608e-03 |
| 10^-4 | -8.603e-02 | -8.971e-02 | 860 | -4.661e-02 |
| 10^-3 | -8.634e-01 | -9.056e-01 | 863 | -4.680e-01 |
| 10^-2 | -8.595e+00 | -9.171e+00 | 860 | -4.669e+00 |
| 10^-1 | -7.938e+01 | -1.006e+02 | 794 | -4.394e+01 |

Slope of log(−λ_min) against log|η| over 10⁻⁶ to 10⁻³: 1.004 (stretched), 1.007 (compressed).

## Arm B: the windows

| L | e^L | C, stretched | C, compressed | e^{L/2} for comparison |
|---|---|---|---|---|
| 6.000 | 403 | 84 | 86 | 20 |
| 8.000 | 2.98e+03 | 120 | 165 | 55 |
| 10.000 | 2.2e+04 | 133 | 202 | 148 |
| 12.000 | 1.63e+05 | 331 | 350 | 403 |
| 13.816 | 1e+06 | 852 | 880 | 1000 |

Slope of ln C against L over the five windows: 0.287. Between neighbouring windows: 0.18, 0.05, 0.46, 0.52.

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | slope between 0.9 and 1.1, both signs | 1.004 and 1.007 | held |
| P2 | C between 1 and 1000 at the full window | 852 and 880 | held (near the upper end) |
| P3 | stretching and compressing within a factor 2 for \|η\| ≤ 10⁻³ | within 5 % | held |
| P4 | C at the full window at least 10 times C at L = 8 | 7.1 times | **failed** |
| P5 | slope of ln C against L between 0.3 and 0.7 | 0.287 | **failed** (by 0.013) |
| P6 | pure translation within a factor 2 of the proper system | 0.54 of it | held |

## Reading

- **A uniform stretch is not a free direction.** KS-78 found a thousand primes movable together without a trace. Moving *all* primes by the same amount is the opposite case: the form answers at first order, in both directions alike, over seven decades of η.
- **It is the sharpest response measured in this line.** At the full window −λ_min = 850·|η|. Extrapolating the straight line, the tolerance 10⁻⁶ is reached at η ≈ 1.2e-09; the smallest η run, 10⁻⁸, is already eight times over it. Moving one prime (KS-73) needed a displacement between about 4·10⁻⁸ (for 101) and 8·10⁻⁷ (for 100 003) in the logarithm to be seen, from the ratios stored there; here a stretch thirty to several hundred times smaller is seen.
- **The reason, as the protocol argued:** the zeros do not object to a uniform movement; the smooth terms do, because they stay where they were. The form is here measuring the fit between the primes and the smooth terms, that is between the primes and the grid of the ordinary integers.
- **Compared with KS-79's gap horizon.** With tolerance 0.01 the gap criterion up to 10⁶ needs η below 10⁻⁸. The form at this window, with its own tolerance, sees 10⁻⁹. The two are of the same order here; that is a coincidence of two chosen tolerances and not a law (see P5).

## Post-hoc observations

- **The growth with the window is not one law.** From L = 6 to 10 the constant barely moves (84, 120, 133); from 10 to log 10⁶ it grows with local slopes 0.46 and 0.52, close to the e^{L/2} of the pole. The fitted slope of 0.29 averages two regimes and describes neither. P5's failure by 0.013 should not be read as "nearly a square-root law".
- **A reading of the two regimes (not tested):** in short windows the sensitivity comes from the small primes and small lags and does not depend on the window; in long ones the mismatch with the pole, which grows as e^{L/2}, takes over.
- **Compressing costs slightly more than stretching** at every window (880 against 852 at the full one; 165 against 120 at L = 8). Not explained.
- **Weights matter by a factor 1.85.** Pure translation gives 461 where the proper stretched system gives 852. P6 held, but closer to its limit than I expected; changing g^{−1/2} along with the position nearly doubles the response.

## What this does not show

- Only the primes moved; pole and archimedean term stayed. The result is about the fit between the two, not about the primes alone.
- One band, five windows. Whether the long-window regime continues as e^{L/2} beyond log 10⁶ is not known.
- The comparison with KS-79 is between two instruments with separately chosen tolerances.
- Nothing about why the form is positive.

## Figure

`paper/fig/sekil_ks82.py` → `sekil-ks82-tr.png`. Eigenvalues are read from the result files of KS-82, KS-73 and KS-78; the form is not recomputed. Three panels: −λ_min against |η| for stretching, compressing and pure translation, with the instrument's tolerance and the point where the extended line meets it; the constant C against the window, with a line of slope e^{L/2} through the last point; and the smallest movement the form detects for three kinds of movement. The thresholds in the third panel are one division of stored numbers: 10⁻⁶ divided by −λ_min/movement at the smallest stored movement (KS-73 for single primes, KS-82 for all primes). For KS-78's compensated set the plotted value, 0.03, is the largest movement that went undetected, a lower bound and not a threshold.

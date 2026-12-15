# KS-87 results, 2026-12-15

Protocol: `../ks87-protocol-2026-12-15.md` (committed before the code). Code: `code/tohum87_kafes.py`. One run.

**Outcome: both gates passed; P1, P2 and P3 held; P4 failed. A fine lattice is, to this form, only a displacement: snapped and randomly jittered primes cost the same, linearly in the step. The cost of mixed-sign displacement hardly grows with the window (a factor 1.4 from L = 8 to the full window, where I predicted at least 3). At the coarsest step, h = 0.1, the lattice costs about a third of what random jitter of the same size costs; that comparison carried no prediction.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | h = 0 reproduces KS-55 at each window | equal to 10⁻⁹ | passed |
| G2 | snapped logarithms are multiples of h | all, at every h | passed |

## Arms A and B: snapped against jittered, full window

78 498 primes in the window. λ_min; jitter from three seeds.

| h | distinct lattice points | snapped | jitter, median | jitter, range | −snapped/h | snapped / jitter |
|---|---|---|---|---|---|---|
| 1e-07 | 78498 | -1.415e-05 | -1.341e-05 | -1.550e-05 … -1.315e-05 | 141 | 1.06 |
| 1e-06 | 78498 | -1.108e-04 | -1.346e-04 | -1.595e-04 … -1.318e-04 | 111 | 0.82 |
| 1e-05 | 72114 | -1.729e-03 | -1.359e-03 | -1.684e-03 … -1.321e-03 | 173 | 1.27 |
| 0.0001 | 29558 | -1.222e-02 | -1.368e-02 | -1.782e-02 … -1.325e-02 | 122 | 0.89 |
| 0.001 | 5563 | -1.517e-01 | -1.371e-01 | -1.849e-01 … -1.330e-01 | 152 | 1.11 |
| 0.01 | 832 | -1.979e+00 | -1.349e+00 | -1.929e+00 … -1.301e+00 | 198 | 1.47 |
| 0.03 | 321 | -3.473e+00 | -3.605e+00 | -5.539e+00 … -3.598e+00 | 116 | 0.96 |
| 0.1 | 113 | -3.779e+00 | -1.022e+01 | -1.134e+01 … -9.838e+00 | 38 | 0.37 |

Slope of log(−λ_min) against log h, snapped, h = 10⁻⁶ … 10⁻³: 1.026.

## Arm C: the window, snapped, h = 10⁻⁴

| L | λ_min | −λ_min/h | KS-82's constant for a common stretch |
|---|---|---|---|
| 6.000 | -6.364e-03 | 64 | 84 |
| 8.000 | -8.632e-03 | 86 | 120 |
| 10.000 | -1.049e-02 | 105 | 133 |
| 12.000 | -1.141e-02 | 114 | 331 |
| 13.816 | -1.222e-02 | 122 | 852 |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | slope between 0.9 and 1.1 | 1.026 | held |
| P2 | −λ_min/h at h = 10⁻⁵ between 5 and 300 | 173 | held |
| P3 | snapped within a factor 2 of jittered at h = 10⁻⁵, 10⁻⁴, 10⁻³ | 1.27, 0.89, 1.11 | held |
| P4 | full window at least 3 times L = 8 | 1.42 | **failed** |

## Reading

- **A fine lattice is invisible as a lattice.** From h = 10⁻⁷ to 0.03 the snapped system costs between 0.82 and 1.47 times the jittered one, inside or near the spread of the three seeds. The form reacts to how far the primes were moved, not to the fact that they now sit on a lattice. At h = 10⁻³ only 5 563 lattice points carry all 78 498 primes, and the form still cannot tell.
- **The cost is first order and smaller than a common stretch.** −λ_min is between 110 and 200 times h. Moving all primes the same way by h/2 costs about 426·h (KS-82); mixed signs cost about a third of that. With the root-mean-square displacement 0.29·h, the cost per unit of typical displacement is about 400 to 700.
- **Mixed-sign displacement does not grow with the window as a common stretch does.** From L = 6 to the full window the constant goes from 64 to 122; for a common stretch it went from 84 to 852. The steep regime of KS-82 above L = 10 is absent here.
- **The threshold.** With −λ_min ≈ 140·h, the tolerance 10⁻⁶ is crossed near h ≈ 7·10⁻⁹ (extrapolated; at h = 10⁻⁷ the form is already at −1.4·10⁻⁵).

## Post-hoc observations

- **At h = 0.1 the lattice is kinder than jitter: −3.8 against −10.2**, a ratio of 0.37, well outside the spread of the seeds (−9.8 to −11.3). At h = 0.03 the ratio is 0.96. The protocol named the place where this could happen: the lattice's period along the critical line, 2π/h, enters what the form can resolve (differences up to 80) when h exceeds about 0.08. The change falls between 0.03 and 0.1, on the side expected. One point, one band; whether it is the lattice's own structure appearing or an accident of this h was not tested. It is the first sign in these runs that being on a lattice, as such, matters to the form.
- **Why P4 failed (a guess).** I carried KS-82's growth over to mixed-sign displacements. A common stretch adds up coherently over all primes, and the primes near the end of the window are the many; with mixed signs their contributions largely cancel and the cost is left to the smaller primes, which every window contains. Not tested.
- **P3 at h = 0.01:** the ratio 1.47 is the largest below the transition; the snapped value (−1.98) lies just outside the jitter range (−1.30 to −1.93). Not in the predicted set; noted.

## What this does not show

- The pole and archimedean terms stayed the integers'. The lattice system was measured against the wrong pole on purpose; its own consistent form was not built, so nothing here says whether a lattice system is positive in its own right.
- One band, one lattice origin, three seeds.
- Nothing about the zeros of the snapped system.

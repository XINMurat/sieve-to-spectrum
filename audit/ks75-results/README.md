# KS-75 results, 2026-12-15

Protocol: `../ks75-protocol-2026-12-15.md` (committed before the code, b1e8a9f). Code: `code/tohum75_sinir.py` (27a8405). One run. Window L = log 10⁶, band 40, dimension 177.

**Outcome: both gates passed. P1, P3, P4, P5 and P6 held; P2 and P7 failed, each narrowly and at one case. The bound of KS-74 is reached because there is room, and it is missed when the free interval is shorter than about 1.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | false mass at 102 reproduces KS-74 to 10⁻⁹ | -0.647625732 | passed |
| G2 | unmoved form reproduces KS-55 to 10⁻⁹ | -1.651e-12 | passed |

## Measurements

ℓ = L − (m − 1)·u is the length of the interval on which a function that reaches the bound is free. r is the cost divided by c(m)·w; r₀ the same with the true form left out; d the number of eigenvalues within 10⁻⁶ of the smallest.

**Arm S3 (three blocks)**

| ℓ | 12.7·ℓ | 1 − r₀ (mass alone) | 1 − r (with the true form) | d | energy in the true form |
|---|---|---|---|---|---|
| 0.05 | 0.6 | 2.3e-01 | 2.8e-01 | 1 | 4.9e-03 |
| 0.1 | 1.3 | 5.4e-02 | 1.4e-01 | 1 | 9.2e-03 |
| 0.2 | 2.5 | 1.8e-03 | 2.0e-02 | 1 | 1.7e-03 |
| 0.4 | 5.1 | 8.0e-07 | 6.7e-03 | 1 | 4.7e-04 |
| 0.6 | 7.6 | 3.4e-10 | 7.8e-04 | 1 | 4.2e-05 |
| 0.8 | 10.2 | below 10⁻¹⁰ | 5.4e-06 | 1 | 2.6e-07 |
| 1.0 | 12.7 | below 10⁻¹⁰ | 9.2e-08 | 1 | 1.8e-08 |
| 1.2 | 15.3 | below 10⁻¹⁰ | 4.4e-10 | 2 | below 10⁻¹⁰ |
| 1.4 | 17.8 | below 10⁻¹⁰ | below 10⁻¹⁰ | 3 | below 10⁻¹⁰ |
| 1.7 | 21.6 | below 10⁻¹⁰ | below 10⁻¹⁰ | 5 | below 10⁻¹⁰ |
| 2.0 | 25.5 | below 10⁻¹⁰ | below 10⁻¹⁰ | 8 | below 10⁻¹⁰ |
| 2.5 | 31.8 | below 10⁻¹⁰ | below 10⁻¹⁰ | 14 | below 10⁻¹⁰ |
| 3.0 | 38.2 | below 10⁻¹⁰ | below 10⁻¹⁰ | 19 | below 10⁻¹⁰ |
| 4.0 | 50.9 | below 10⁻¹⁰ | below 10⁻¹⁰ | 31 | below 10⁻¹⁰ |

**Arm S2 (two blocks)**

| ℓ | 12.7·ℓ | 1 − r₀ (mass alone) | 1 − r (with the true form) | d | energy in the true form |
|---|---|---|---|---|---|
| 0.05 | 0.6 | 7.7e-01 | 1.0e+00 | 1 | 1.2e-05 |
| 0.1 | 1.3 | 1.5e-01 | 8.8e-01 | 1 | 1.6e-03 |
| 0.2 | 2.5 | 4.7e-03 | 1.7e-01 | 1 | 1.2e-03 |
| 0.4 | 5.1 | 1.6e-06 | 2.4e-02 | 1 | 5.5e-05 |
| 0.6 | 7.6 | 5.0e-10 | 2.4e-03 | 1 | 8.0e-06 |
| 0.8 | 10.2 | below 10⁻¹⁰ | 3.4e-05 | 1 | 2.9e-07 |
| 1.0 | 12.7 | below 10⁻¹⁰ | 1.9e-06 | 1 | 2.2e-08 |
| 1.2 | 15.3 | below 10⁻¹⁰ | 6.4e-09 | 2 | below 10⁻¹⁰ |
| 1.4 | 17.8 | below 10⁻¹⁰ | below 10⁻¹⁰ | 3 | below 10⁻¹⁰ |
| 1.7 | 21.6 | below 10⁻¹⁰ | below 10⁻¹⁰ | 7 | below 10⁻¹⁰ |
| 2.0 | 25.5 | below 10⁻¹⁰ | below 10⁻¹⁰ | 8 | below 10⁻¹⁰ |
| 2.5 | 31.8 | below 10⁻¹⁰ | below 10⁻¹⁰ | 14 | below 10⁻¹⁰ |
| 3.0 | 38.2 | below 10⁻¹⁰ | below 10⁻¹⁰ | 19 | below 10⁻¹⁰ |
| 4.0 | 50.9 | below 10⁻¹⁰ | below 10⁻¹⁰ | 32 | below 10⁻¹⁰ |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | mass alone: reached for ℓ ≥ 0.6, missed by more than 10⁻³ at 0.05 | 3·10⁻¹⁰ and 5·10⁻¹⁰ at 0.6; 0.23 and 0.77 at 0.05 | held |
| P2 | with the true form, 1 − r > 10⁻³ for every ℓ ≤ 0.6 | S3 at 0.6 gives 7.8e-04 | **failed** (one case of ten) |
| P3 | 1 − r < 10⁻⁸ for ℓ ≥ 2.5 | all below 2·10⁻¹¹ | held |
| P4 | S3 crosses at 1.0, 1.2, 1.4 or 1.7 | 1.0 | held |
| P5 | S2 crosses at the same ℓ or its neighbour | 1.2 | held |
| P6 | d within 8 of 12.7·ℓ − 19 at ℓ = 2.5, 3, 4 (13, 19, 32) | 14, 19, 31 | held |
| P7 | where reached, energy in the true form below 10⁻⁸ | S3 at ℓ = 1.0: 1.8e-08 | **failed** (one case of fifteen) |

## Reading

- **The exactness of KS-74 is a count.** With the true form left out, the test functions reach the bound as soon as the free interval holds a few of them: to 10⁻⁶ at ℓ = 0.4, to 10⁻¹⁰ at 0.6. With the true form present it takes until ℓ = 1.0 to 1.2. The difference is what the true form's non-null directions cost, and beyond ℓ = 1.4 they cost nothing that can be measured.
- **The number of spare directions is counted correctly.** At ℓ = 2.5, 3 and 4 the smallest eigenvalue is 14, 19 and 31-fold degenerate against 13, 19 and 32 from 12.7·ℓ − 19, and the same in both arms. The 19 is the number of non-null directions of the true form at this window (KS-56); it was put into the formula before the run.
- **Two blocks and three blocks cross at the same place** (1.2 and 1.0). The number of conditions does not depend on how many copies of the lag fit, as the argument said.
- **So there are lags where the bound is missed, and KS-74 happened not to contain one.** Its shortest free interval was 1.39. A lag that fits the window almost exactly, ℓ below about 1, costs less: at ℓ = 0.1 the cost is 86 % of the bound for three blocks and 12 % for two.
- **The same count stands behind KS-55 and KS-73.** "Deleting a prime costs exactly its weight" is the case m = 2 with a long free interval. It should fail for a prime just below the edge of the window, where ℓ = L − log p is short. Not run here.

## The two failures

- **P2** asked for a miss of more than 10⁻³ up to ℓ = 0.6; S3 at 0.6 misses by 7.8·10⁻⁴ (S2 by 2.4·10⁻³). The bound is missed there, a little less than the threshold. The threshold was a guess.
- **P7** asked for energy below 10⁻⁸ wherever the bound is reached. At S3, ℓ = 1.0 the bound is reached to 9·10⁻⁸ with energy 1.8·10⁻⁸. The two numbers are of the same size, as they should be: the miss *is* the energy. The prediction's two thresholds (10⁻⁶ for reached, 10⁻⁸ for energy) did not fit together.

## Post-hoc observations

- **The approach is exponential.** In S3, 1 − r falls by roughly two decades per 0.2 of ℓ between 0.6 and 1.2 (7.8·10⁻⁴, 5.4·10⁻⁶, 9.2·10⁻⁸, 4.4·10⁻¹⁰). With the form left out it falls by three to four decades per step. This is how concentration of band-limited functions improves with the length of the interval. Not predicted in this form.
- **The crossing is earlier than nineteen conditions would give.** 12.7·ℓ is 12.7 at ℓ = 1.0, close to the twelve strong directions; the seven weak ones seem to cost too little to matter at 10⁻⁶. One window.
- **d − (12.7·ℓ − 19)** is +4, +2, +2, +1, 0, −1 from ℓ = 1.4 to 4 in S3: the offset drifts slowly.
- **At ℓ = 0.05 with two blocks the false mass costs almost nothing** (1 − r = 0.9996): a mass at the very edge of the window is nearly invisible to the form.

## What this does not show

- About the instrument: how many test functions a window holds against how many directions the true form occupies there. The rank 19 is the zeros below the band; nothing about why they are where they are.
- One window, one band. The argument says the crossing scales as (zeros in the band)/(band/π); not tested.
- The prolate argument is from memory; no literature search was made.

## Figure

`paper/fig/sekil_ks75.py` → `sekil-ks75-tr.png`, drawn from `results.json` without recomputing anything: a sketch of the free interval for a long and a short case; the distance from the bound against ℓ, with and without the true form, at two and three blocks; and the degeneracy of the smallest eigenvalue against the line 12.7·ℓ − 19. Values below 10⁻¹³ are drawn at 10⁻¹³; the two solid curves sit at different heights there because of rounding, not because of the form.


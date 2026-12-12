# KS-23 results, 2026-12-12

The protocol `../ks23-protocol-2026-12-12.md` was committed before the run. Amendment 1 was written after run 1 failed the gate and before any fit was made. Raw outputs:
- run 2: `results.json`;
- run 1: `results_run1_gate_failed.json`.

| | Prediction | Result | Verdict |
|---|---|---|---|
| Gate, run 1 | FFT A(n) and Q(10⁴) exact | float64 FFT error 9·10⁻⁷ relative | **failed**, so Amendment 1 was applied |
| Gate, run 2 | the same | exact limb convolution | passed |
| P1 | M^Q_k/P^Q_k ∈ [0.9, 1.1] for k = 1, 2, 3 | 1.017, 0.970, 0.939 | passed |
| P2 | rank agreement in at least 5 of 6 places | 4 of 6 | **refuted** |

## Why P2 fails

Two pairs of waves have predicted amplitudes within 6 % and 39 % of each other, and both pairs swap places in the measurement:
- k = 3 and k = 5: predicted 4.10·10⁻⁴ and 3.86·10⁻⁴, measured 3.85·10⁻⁴ and 3.95·10⁻⁴;
- k = 4 and k = 6: predicted 1.78·10⁻⁴ and 2.47·10⁻⁴, measured 2.06·10⁻⁴ and 2.38·10⁻⁴. This pair does not actually swap, but the k = 4 measurement is 16 % above its prediction.

The range here is 10⁷, against 10⁸ in KS-18, so resolving waves 3–6 to within ±10 % was too ambitious. Rule P2 was too strict for this resolution. It remains refuted as written.

## Descriptive

For k ≤ 10 the ratios are 1.02, 0.97, 0.94, 1.16, 1.02, 0.96, 1.18, 1.31, 0.76 and 1.01. Including the ten wave terms reduces the residual standard deviation by a factor of 4.7, from 2.5·10⁻³ to 5.3·10⁻⁴.

## Reading

The linear mechanism of KS-19 carries the radical's γ/2 waves into its additive average. The transfer factor 2C/|(w + 1)(w + 2)| predicts the first three amplitudes to within 6 %. The finer ordering of the weaker waves is not resolved at this range.

# KS-28 results, 2026-12-12

The protocol `../ks28-protocol-2026-12-12.md` was committed before the run.

## Gate

The synthetic test used 5 zeros plus noise. All 5 were recovered: γ to within 0.004 and β to within 0.008. **Passed.**

## Predictions

| | Prediction | Result | Verdict |
|---|---|---|---|
| P1 | γ̂ within 0.02 of γ₁…γ₅ | errors 0.003, 0.010, 0.004, **0.025**, 0.003 | **refuted** (γ₄ misses by 0.005) |
| P2 | β̂ ∈ [0.4, 0.6] for k = 1–3 | 0.492, 0.508, 0.490 | passed |
| P3 | injected (0.6, 35) is recovered | (0.5989, 35.003) | passed |
| Better than KS-20? | injected β within ±0.03 of 0.6 and k = 1 error < 0.024 | 0.599, 0.008 | **yes** |

## Descriptive

The pencil found 13 modes below γ = 60. Twelve of them line up with zeros: 14.13, 21.03, 25.01, 30.45, 32.93, 37.6, 40.96, 43.39, 48.07, 49.85, 53.01 and 59.83. The values of β̂ for these mostly fall between 0.47 and 0.51. Two lie outside that range: 0.429 at γ ≈ 43.4 and 0.581 at γ ≈ 56.9. The mode at 56.86 has no zero beside it; the nearest zero is 56.45.

## Reading

As a measuring instrument, the shift operator of the prime signal clearly beats KS-20. Out to 10⁷ it recovers an injected off-line zero at β = 0.6 to within 0.001, where KS-20 got 0.557. On the real data it reads β ≈ ½ to within about 0.01 for the first zeros.

This is not a Hilbert–Pólya operator. The operator is built from the data, and "unitarity" (|λ| = 1, i.e. β = ½) is measured on it, not proved. P1 is refuted at the preregistered threshold, because γ₄ misses by 0.005.

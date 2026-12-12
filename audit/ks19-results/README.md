# KS-19 results, 2026-12-12

Protocol: `../ks19-protocol-2026-12-12.md`. It was committed in 12fcdc3 before the run. The raw output is in `results.json`.

| | Prediction | Result | Verdict |
|---|---|---|---|
| G1 | KS-18 A1 reproduced | 3 of 5 near; peak/median 4.880 | passed |
| P1 | ĉ (uniform) in [3, 5], point prediction 4 | **ĉ = 4.010** | passed |
| P2 | after subtracting ĉ·(ψ(n) − n): at most 1 of 5 near | 0 of 5; peak/median 1.95 | passed |
| P3 | control (phase-randomised ψ − n, same budget): at least 3 of 5 remain | 3 of 5; peak/median 4.28 | passed |

Descriptive. In the modulated variant, ĉ = 2.003, close to the 2 that the mechanism predicts, and 0 of 5 peaks are near zeros after subtraction. Each fit explains about 0.5 % of the variance, so the zero signal is a small part of the remainder but all of its spectral structure.

Reading. At 4·10⁶ the pointwise zero signal in the Λ-weighted Goldbach remainder is, to within 0.3 % in its coefficient, the linear image 4(ψ(n) − n) predicted from Fujii's average. Once that image is removed, no zero peak is left. Within this measurement, the additive fiber carries no zero signature of its own. The range is finite and nothing here is a theorem.

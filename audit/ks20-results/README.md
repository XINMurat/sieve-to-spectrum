# KS-20 results, 2026-12-12

Protocol `../ks20-protocol-2026-12-12.md`, committed in 4e318aa before the run. Raw output: `results.json`.

| | Prediction | Result | Verdict |
|---|---|---|---|
| P0 | injected β = 0.6 recovered in [0.55, 0.65] | 0.557 | passed (at the lower edge) |
| P1 | β̂ in [0.40, 0.60] for k = 1, 2, 3 | 0.490 ± 0.024, 0.561 ± 0.041, 0.571 ± 0.064 | passed |
| P2 | each \|β̂_k − 0.5\| < \|β̂_inj − 0.5\| + 0.05 | holds | passed (formally) |

**Read honestly, the pass is narrow.**
- The injected β = 0.6 comes back as 0.557.
- The real waves k = 2 and k = 3 come back at 0.561 and 0.571.
- At this range the instrument therefore does **not** separate β = 0.5 from β = 0.6, except for the strongest wave. For k = 1 the standard error is 0.024 and β̂ = 0.490.
- For k ≥ 4 the estimates scatter from 0.32 to 0.92, with standard errors of 0.08 to 0.39.
- With no wave present at the injection frequency, the real series gives 0.27 ± 0.20.

**Conclusion.** Amplitudes do carry β in principle. With four windows on 10³ ≤ x ≤ 10⁸, the resolution is about ±0.05 for the largest wave only. The sentence in §3 should say that positions are blind to β and amplitudes see it only weakly at this range. It should not say that the spectrum sees β.

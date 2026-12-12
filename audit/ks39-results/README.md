# KS-39 results, 2026-12-13

The protocol `../ks39-protocol-2026-12-13.md` was committed before the run (47c7f5e). It took one run of 47 s.

## Verdicts

| | Prediction | Result | Verdict |
|---|---|---|---|
| A1 | every pair with r ≥ 1.2 is split | 69/74 split | **refuted** |
| A2 | ≥ half of pairs with r < 0.8 not split | 32/39 not split | held |
| B1 | M = 40: γ₄ missed at L = N/4 and N/2 | 0.030 and **0.018** | **refuted** |
| B2 | L = N/3: γ₄ recovered at M = 80 or 120 | 0.021, **0.0196** | held, barely |
| C-no-tail | γ₄ error changes < 0.005 | 0.0006 → 0.0004 | held |
| C-tail | γ₄ error smaller at M = 120 | 0.0054 → 0.0024 | held |

**M1 refuted. M2 refuted.**

## What the numbers say

- **Moitra orders the outcome, but it is not a hard threshold.**
  - Split rate: 93 % at r ≥ 1.2, 53 % between 0.8 and 1.2, 18 % below 0.8.
  - Of the five failures above 1.2, three lie near the threshold at short windows (r = 1.25–1.43). Two are γ₂₈/γ₂₉ at L = N/2 (r > 2). There the amplitude 2/|ρ| ≈ 0.04 is only about twice the noise. That is an SNR limit, which separation alone does not capture.
- **γ₄ on real data sits near 0.02 whatever we do.**
  - Over the five settings its error was 0.030, 0.025, 0.018, 0.021 and 0.020.
  - Neither L nor M moves it decisively. Both B1 and B2 sit within a hair of the 0.02 threshold.
  - The controls behave as predicted: the tail does bias γ₄ in synthetic data, and extra M removes that bias. But on real data this effect is 0.003, too small to explain the 0.025 miss.
- **Post-hoc reading (not preregistered).** The KS-28 miss looks like an error floor of about 0.02 on γ₄ in this window (u up to log 10⁷). Neither resolution nor truncation explains it. The remaining candidates are the step-function terms of ψ and the finite range of X. Only a larger X could separate them.

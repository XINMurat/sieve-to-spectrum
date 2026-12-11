# KS-14c prospective protocol — 2026-12-11

Recorded before execution. Follow-up to KS-14a, whose control A3 failed by design error. **What is and is not prospective:** the KS-14a
spectrum on [10³, 10⁷] has been seen (top five peaks near γ₁/2, γ₂/2, γ₅/2, γ₆/2, γ₃/2). The null comparison below and every result on the
extended window [10³, 10⁸] have not been seen.

**Pipeline.** Identical to KS-14a (detrend on {1, e^{−u/4}, u e^{−u/4}}, Hann window, zero-padding to 2¹⁸, angular frequency in u = log x,
peaks in ω ∈ [2, 20]), with 2¹⁴ grid points on the chosen window. rad from the multiplication-table sieve (int32 up to 10⁸).
C = ∏_{p ≤ 10⁸} (1 − 1/(p(p+1))).

**Statistic.** T = the number of the five largest peaks lying within ±0.15 of some γ_k/2, k = 1…10
(targets in [2, 20]: 7.0674, 10.5110, 12.5054, 15.2124, 16.4675, 18.7931). Under a uniform-position model each peak lands near a target with
probability ≈ 6·0.3/18 = 0.1.

**Null (surrogates).** f(n) = n·g(π(n)), where g = rad(n)/n and π is a uniform random permutation of {1, …, 10⁷} (numpy seed 1, 200 draws).
This keeps the mean of rad(n)/n, hence the C x²/2 growth, and removes the arithmetic. Applied on [10³, 10⁷] only (cost).

**Instrument gate.** G1: rad from the int32 sieve equals trial division for n ≤ 10⁴ and for 1000 random n ≤ 10⁸ (seed 2).
G2: the KS-14a main result is reproduced on [10³, 10⁷] (largest peak within 0.01 of 7.077).

**Targets.**
- P1 (new data): on [10³, 10⁸], T ≥ 4.
- P2 (control): on [10³, 10⁷], the share of surrogates with T_sur ≥ T_obs is ≤ 1 %.
Both must hold for the KS-14a reading "the error term of Σ rad(n) carries the zeta zeros at γ/2" to move from [H] to [K] (numerical, finite range).

**Breaking points (written now).** The surrogate's fluctuations grow like x^{3/2} (random-walk), larger than the x^{5/4} signal; the null
therefore tests "arithmetic-free fluctuations do not align with γ/2", not a variance-matched alternative. The ±0.15 window and k ≤ 10 are
choices made after seeing KS-14a's peak spacing.

Scope: finite x ≤ 10⁸; a spectral observation, not a test of RH. Preserve failures, hashes, versions, UTC.

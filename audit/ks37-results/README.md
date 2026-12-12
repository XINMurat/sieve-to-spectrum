# KS-37 results: the far branch over 𝔽₂[t], 2026-12-13

The protocol (`../ks37-protocol-2026-12-13.md`) was committed before the run. The gate passed.

| S | degree bound | S-units | solutions | primitive | largest h, primitive | largest q, primitive | largest q, all | P1 | P2 | P3 |
|---|---|---|---|---|---|---|---|---|---|---|
| {t, t+1} | 30 | 496 | 5 | 1 | 1 | 0.50 | 8.0 | held | held | held |
| + t²+t+1 | 30 | 2 856 | 29 | 7 | 3 | 0.75 | 8.0 | held | held | held |
| + t³+t+1 | 24 | 4 225 | 98 | 28 | 5 | 0.86 | 8.0 | held | held | held |

**What the predictions say.**
- Every primitive solution has quality below 1 (P1).
- Every solution with quality ≥ 1 is a Frobenius copy (a, b, c)^(2^m) of a primitive one (P2).
- No primitive solution has deg c ≥ deg ∏S (P3).

All three are consequences of Mason–Stothers. This run checks the code and the reading of the theorem; it is not a test of the theorem.

**Comparison with ℤ (descriptive).**
- Over 𝔽₂[t] the primitive solutions number 1, 7 and 28. Over ℤ, KS-36 counted 4, 17 and 63.
- Over 𝔽₂[t] the primitive solutions stop at h ≤ 5, a bound fixed by the degree of ∏S.
- Above that, the far branch holds only Frobenius copies. Their quality is 2^m times that of the original, so it is unbounded; the largest here is 8.0.

See `far_branch_Z_vs_F2.png`.
- **Left, ℤ:** the hits run out to h = 8.38 with no theorem bounding them, and the far hits have quality around 1.5.
- **Right, 𝔽₂[t]:** primitive hits form a closed block at small h with quality < 1. Everything farther out is grey: squares, where the derivative vanishes.

**Reading (the author's, not a result).** Figure 13 is a picture of how much room addition leaves near the diagonal. Over 𝔽₂[t] the derivative closes off that room for every primitive triple, and the only way out is the Frobenius, which kills the derivative. Over ℤ there is no derivative and no Frobenius, and the far branch has neither a wall nor an explanation.

This is where the missing dimension would act. That fits the reading of §7, but it does not show that a derivative over ℤ is possible.

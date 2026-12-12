# KS-18 results, 2026-12-12

- Protocol: `../ks18-protocol-2026-12-12.md`, SHA-256 cdf5583c…765e. It was committed in a4288ae before the run.
- Raw output: `results.json`.
- Instrument gate (G1–G3): passed. The ψ positive control put 5 of 5 peaks near zeros.

**Implementation note.** The first run was stopped during A1 because the singular series was computed by an O(π(N)·N) loop. Only the gate had run at that point. The loop was replaced by a sieve, which gives the same values. The protocol is unchanged and no outcome had been seen.

| Part | Prediction | Result | Verdict |
|---|---|---|---|
| A1 P1a | Averaged Goldbach count Y(N): at least 3 of the 5 largest peaks near zeros | 5 of 5 (14.16, 21.02, 25.05, 30.44, 32.90); peak/median 24 | passed |
| A1 P1b | Pointwise remainder plus injected Fujii signal: at most 1 of 5 near zeros (no power) | **Refuted.** The remainder alone, R(n) − n𝔖(n) with Λ weights, already has 3 of 5 (14.00, 21.00, 37.54); peak/median 4.9 | refuted |
| A2 P2a | M_k/P_k in [0.67, 1.5] for k = 1, 2, 3, 5, 6 | 0.996, 1.000, 1.005, 1.002, 0.984; k ≤ 8 all within 3 % | passed |
| A2 P2b | P₄ the smallest of P₁…P₆ | P₄ = 0.0302, against P₁ = 0.129 | passed |
| A2 P2c | M₄ the smallest of M₁…M₆ | M₄ = 0.0296 | passed |
| A2 P2d | Variance-matched null: no copy above 3 of 5 | max 3 of 5 in 200 copies | passed |
| A3 P3a | Accurate integral: median G/HL in [0.985, 1.015] | 0.9706 | refuted |
| A3 P3b | Quadrature explains more than half of the shortfall | 35 % | refuted |
| A4 P4 | "Defect concentrated in high-quality triples" not supported | median ρ 0.620 (q > 1.2) against 0.757 overall; κ = 0 share 0.50 against 0.61 | prediction passed; the paper's sentence fails |
| A5 P5a | Fixed h: at most 1 of 5 near zeros; refuted at 3 or more | h = 2: 0, h = 6: 1, h = 30: 2 | **undecided** (between the prediction and the refutation threshold) |
| A5 P5b | All-pairs average: at least 3 of 5 | 5 of 5; peak/median 30 | passed |

## Descriptive

**A1.**
- Std of r/√n is 12.9, against 0.34 for the injected signal.
- The earlier flat spectrum (KS-04, peak/median 1.9) used unweighted counts and the main term 2C₂ n/log²n with a truncated singular series. With Λ weights and the exact n𝔖(n), the zeros show pointwise as well, at 4·10⁶.

**A3.**
- Λ-weighted median R(s)/(s𝔖(s)) = **0.998**.
- The unweighted shortfall that remains (≈ 3 %) therefore comes from the log-integral approximation of the unweighted count, not from the arithmetic.
- 10 000 < s ≤ 20 000: 0.977.

**A4.**
- Median ρ falls as q rises: 0.757, 0.730, 0.685, 0.619, 0.620 across the q bins.
- The κ = 0 share shows no trend.
- Spearman correlations: q against ρ 0.048; q against κ −0.121.

**A2.**
- The amplitude prediction uses ζ(ρ/2)·H(1 + ρ/2) / (2ζ′(ρ)(1 + ρ/2)) with H_p = 1 + p^{1−2s} / ((1 − p^{−s})(1 + p^{1−s})).
- The γ₄/2 wave is weak because |ζ(ρ₄/2) H| / |ζ′(ρ₄)| is small. It is not a measurement artefact.

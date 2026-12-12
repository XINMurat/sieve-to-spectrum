# KS-34 results, 2026-12-13

Protocol: `../ks34-protocol-2026-12-13.md`, committed before the run.

**Data.** 91 806 pairs of odd primes p < ℓ ≤ 3000.

| | Prediction (base rate) | Result | Verdict |
|---|---|---|---|
| Gate | log rule on 1000 triples; q_1093(2) = 0 | exact | passed |
| P1 | Pearson r inside the 1–99 % shuffle band | r = −0.0010; band [−0.0076, 0.0072] | held |
| P2 | 10×10 χ² against independence, p > 0.01 | χ² = 92.1 (81 df), p = 0.19 | held |

**Descriptive.**
- Spearman: −0.0010.
- Subsets:

  | Subset | r | Pairs |
  |---|---|---|
  | ℓ ≡ 1 (mod p) | −0.039 | 782 |
  | ℓ ≡ −1 (mod p) | +0.022 | 791 |
  | (p/ℓ)(ℓ/p) = +1 | −0.0001 | 68 153 |
  | (p/ℓ)(ℓ/p) = −1 | −0.004 | 23 653 |

  The standard error for about 780 pairs is roughly 0.036, so every subset is within noise.
- Zeros: X = 0 occurs in 686 pairs, against 716 expected from Σ 1/p. Y = 0 occurs in 69 pairs, against 73 expected from Σ 1/ℓ. The asymmetry comes only from p < ℓ.

**Reading.** On this range, the logarithm of one prime evaluated at another tells us nothing about the reverse. The two quantities are q_p(ℓ) and q_ℓ(p), and they behave like independent uniform variables. Quadratic reciprocity ties (p/ℓ) to (ℓ/p), but it leaves no trace in the Fermat quotients either. The per-prime logarithms of Figure C do not bind to each other pairwise, at least at this resolution. The base rate held again. Across KS-27 to KS-34, no clean prime-specific imprint has been found: KS-29 was absorbed by a matched control (KS-30), KS-33 was marginal and KS-32 gave no verdict.

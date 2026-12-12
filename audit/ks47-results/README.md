# KS-47 results, 2026-12-13

The protocol `../ks47-protocol-2026-12-13.md` was committed before the run. It took one run of a few seconds.

## Verdicts

| | Required | Result | |
|---|---|---|---|
| G | null CV_p identical to KS-46 | identical | passed |
| P1 | r_∞ inside the range of r_p | r_∞ = 0.144, range 0.079–0.246 | held |
| P2 | position p* ∈ [2, 5] | **p* = 3.08** | held |

The null CV_∞ is 0.5925, matching the heuristic 1/(1 + log 2) ≈ 0.59 written in the protocol.

## Reading

- **Once the random-triple baseline is removed from every place, ∞'s excess (0.144) is almost exactly that of 3 (0.141).** The S-unit structure adds to the spread at ∞ as much as it adds at the prime 3.
- KS-45's claim survives the correction that removed its claim about 2. Its position moves from 2.65 (straight line, uncorrected) to 3.08 (baseline-corrected, on the residual curve).
- So, measured against the same random baseline at every place, the archimedean place behaves like a small prime, near 3. This is the ℤ counterpart of KS-38, where over 𝔽₂[t] ∞ is exactly a prime.
- **Limits.**
  - This is one statistic.
  - The null for ∞ depends on how random triples are drawn (c uniform, a uniform below c/2), and so do the nulls for the primes. Both come from the same draw, which is the point of the comparison, but the draw is a choice.

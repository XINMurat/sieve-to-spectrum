# KS-38 results: the place at infinity over 𝔽₂[t], 2026-12-13

The protocol `../ks38-protocol-2026-12-13.md` was committed before the run. The gate passed.

| | Prediction | Result |
|---|---|---|
| P1 | σ: t ↦ 1/t is a bijection between the primitive solutions of S₄ and of S₄* | 28 ↔ 28, held |
| P2 | Projective quality is invariant | held |
| P3 | The ∞-order before σ equals the t-order after σ | held, all 28 |
| P4 | N ≤ deg_proj rad − 2 | held |
| P5 | Equality occurs | held, 7 tight solutions |

**Descriptive**

- **∞ divides abc in every one of the 28 primitive solutions.** The three degrees are never all equal. The reason is elementary: over 𝔽₂ every nonzero polynomial is monic, so if deg a = deg b then deg(a + b) < deg a. In a + b = c, two of the three terms therefore share the top degree, and the third is lower.
- **All 7 tight solutions involve ∞.** Without the term for ∞ the bound would be N ≤ deg rad_fin − 2, which these solutions break by exactly 1. Example: 1 + t = t + 1, with N = 1 and projective radical 3.
- **The far branch is t-adic closeness after σ, triple by triple.** The ∞-order runs from 1 to 5, and each value reappears as a t-order.

**Reading (the author's).** Over 𝔽₂[t] the wall of Figure 14 is not a property of "far along the branch". It is Mason's inequality counting ∞ exactly like any finite prime. Moving ∞ to t moves the far branch with it and changes nothing else. Over ℤ no such move exists (Y6, still [S]). This sharpens the reading after KS-37: whatever plays the role of the derivative must count the archimedean place on an equal footing with the primes. This is what the Arakelov and 𝔽₁ programmes aim at. Prior art on this point has not been searched here.

# KS-51 results, 2026-12-13

The protocol `../ks51-protocol-2026-12-13.md` was committed before the run. It took one run of 15 s, covering 642 primes in [101, 5000].

## Verdicts

| | Required | Result | |
|---|---|---|---|
| G | random control within 0.05 of 0.255 | 0.256 | passed |
| P1 | median gap at 2500–5000 ≥ 0.5 × median at 101–500 | 0.0765 against 0.141, ratio **0.54** | held, barely |
| P2 | R² of log gap on log ord₂, log ord₃, log P ≤ 0.5 | **R² = 0.996** | refuted as written |

## Reading

- **P2 was badly designed, and the refutation says something other than what it was meant to test.**
  - The regression included log P, and log P alone explains everything: the coefficients of log ord₂ and log ord₃ are 0.0004 and 0.0016.
  - A post-hoc fit of log gap on log P alone gives slope −0.234, R² = 0.996.
  - The residuals do not correlate with the orders (r = 0.03 for ord₂/P, 0.12 for ord₃/P). The 62 primes with ord₂ < P/10 have mean residual 0.001.
  - **So the mixing is not explained by the multiplicative orders.** The worry in seed Z2 ("the mixing is 1D, via the orders") does not hold. But the preregistered criterion was refuted, so this stays post-hoc.
- **P1 held only because the range is short.** The gap decays as a power law, about P^{−0.23}, a factor 0.58 over this decade. A wider range would refute P1.
  - The graph is not an expander family. That agrees with the base rate written in advance: the affine group is solvable (Lubotzky–Weiss, from memory).
  - At P ≈ 5000 its gap is about a third of a random 6-regular graph's.
- **The decay is smooth and universal across primes, independent of the arithmetic of 2 and 3 mod P.**
  - The exponent −0.23 is close to −¼. Given KS-45 to KS-50, this is not interpreted [NK].
  - A plausible elementary reading: x ↦ x + 1 alone mixes in about P² steps. The dilations shorten that, but only polynomially. This is not checked.

## For the two-dimensional question

Combining both operations in one group does give a structure that no single operation has: mixing that depends neither on the order of 2 nor on that of 3. But it does not expand. The affine group couples + and × without a spectral gap, so there is no "positivity" of this kind.

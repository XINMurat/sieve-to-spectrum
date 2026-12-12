# KS-44 results, 2026-12-13

The protocol `../ks44-protocol-2026-12-13.md` was committed before the run. It took one run of 56 s.

## Verdict: "no symmetry, parts not countable" (Ç2)

| | Required | Result | |
|---|---|---|---|
| G1 | m_∞, m_t, m_{t+1} identical over 𝔽₂[t] | identical (29 solutions) | passed |
| G2 | normalised m_∞ ~ m_{t²+t+1}, p > 0.05 | p = 0.92 | passed |
| P1 | ∞ against finite places, p < 0.01 | p = 5·10⁻¹⁵ | rejected (as predicted) |
| P2 | 2 against odd places, p < 0.01 | p = 2·10⁻²³ | rejected (as predicted) |
| C | 3 against p ≥ 5, p > 0.05 | p = 10⁻⁴⁷ | **failed** |

The control failed, so by the protocol the test cannot count parts. Every place differs from every other. This is what Ç2 warned: over ℤ nothing moves places into one another, so heterogeneity is the default.

G2's power is low (29 solutions over 𝔽₂[t]).

## Post-hoc reading (not preregistered)

The coefficient of variation of the normalised proximity falls steadily with log p, and ∞ sits inside that trend, not outside it:

| place | 2 | ∞ | 3 | 5 | 7 | 11 | 13 |
|---|---|---|---|---|---|---|---|
| CV | 0.73 | 0.70 | 0.69 | 0.61 | 0.56 | 0.52 | 0.47 |

- **2 is not an outlier.** It is the first point of a smooth trend. (It divides every solution, by parity.)
- **∞ behaves like a small prime,** placed between 2 and 3 on this measure.
- **So on this statistic the heterogeneity looks like one size-dependent pattern, not separate breaks at 2 and ∞.** That leans towards "one structure, seen at places of different size". But it was read after the run, on one statistic. It is a seed for a preregistered test (for example: does ∞ fall on the CV-against-log p line fitted on the finite places?), not a finding.

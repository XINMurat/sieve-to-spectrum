# KS-58 results, 2026-12-13

The protocol `../ks58-protocol-2026-12-13.md` and the code were committed before the run (d1200b4). One run of 2 min 12 s. Cut-off heights y = 1, 2, 5; range 1 < t < 50, where s = ½ + it.

| | Required | Result | |
|---|---|---|---|
| P1 | count on the line = winding number, each y | 29 = 29, 40 = 40, 54 = 54 | held |
| P2 | N₂ − N₁ ∈ {10, 11, 12}; N₅ − N₁ ∈ {24 … 27} | 11 and 25 | held |
| P3 | dt/dy < 0 at every cut-off zero of y = 1 with t ≥ 5 | all 29 negative, −1.95 … −12.8 | held |
| P4 | median normalised distance to γ/2 in [0.10, 0.40] for each y; none below 0.001 | y = 1: **0.059**; y = 2: 0.270; y = 5: 0.342; smallest 0.009 | refuted (y = 1) |

The largest phase step along the contour was 0.087 rad, so the winding numbers are safe.

## Reading

- **P1–P3: the demonstration is as the theorem says.** Closing the cusp at height y puts zeros on Re s = ½, all of them, and they slide down as y grows, each at its own speed.
- **P4 failed at y = 1, in the direction the protocol called unexpected.** At y = 1 the cut-off zeros are not unrelated to γ/2. Every one of the 28 Riemann zeros compared has a cut-off zero within 0.2 of a gap, the median is 0.059, and unrelated points would give 0.25. At y = 2 and y = 5 the two sets look unrelated (0.27 and 0.34).
- So the statement of seed W3, "what the cut-off carries onto the line is not γ/2", is true as written (no distance is zero) and wrong in spirit at y = 1: there the cut-off zeros shadow the Riemann zeros.

## Post-hoc (not preregistered)

- **At y = 1 the counts agree:** 29 cut-off zeros in 1 < t < 50, and 29 zeros of ζ with γ/2 below 50.
- **The cut-off zero sits just below γ/2 in the cases looked at:** 6.975, 10.402, 12.423, 15.084 against γ/2 = 7.067, 10.511, 12.505, 15.212.
- **A candidate reason, from memory and not checked against a source.** At y = 1 the function on the line is 2·Re ξ(1 + 2it), which is ξ evaluated half a unit to the right of the critical line, plus its mirror image. If the zeros of ξ are on the critical line, the phase of ξ(1 + 2it) turns by about π as 2t passes each γ, over a width of about ½, and the real part changes sign once near each γ. The gaps between zeros below 100 are 2 to 7, so the displacement is a small part of a gap. For y > 1 the factor y^{it} adds its own rotation and the zeros detach. This is an averaging of ξ over a shift, of the kind studied by Pólya and de Bruijn; I have not verified that attribution.
- If that reason is right, the shadowing is not a new link. It would say that at y = 1 the cut-off reads ζ on the line Re = 1, one half to the right of where the zeros are, and that it sees each zero as a turn of phase, not as a zero.

## What it does not show

- P1 is a theorem (Hejhal; Lagarias–Suzuki); the run only confirms the code.
- The failure of P4 calls for the second, preregistered look that the protocol named: the same comparison at higher t, where the gaps shrink towards the shift ½ and the candidate reason predicts the shadowing to weaken. Not done.
- The link between a₀ and the self-adjoint problem of the cut surface is from memory.
- Nothing here shows that a closure of the cusp could or could not give the zeros of ζ.

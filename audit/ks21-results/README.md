# KS-21 results, 2026-12-12

Protocol: `../ks21-protocol-2026-12-12.md`, committed in 0203c8b before the run. Raw output is in `results.json`.

The first run stopped before the gate with a Python scoping error (`res |= …` inside `main`). It was changed to `res.update(…)` and nothing else changed. At that point no prediction had been computed or seen.

| | Prediction | Result | Verdict |
|---|---|---|---|
| G1 | sieve φ = sympy.totient | yes | passed |
| G2 | Riesz route = direct sum at 10⁴ | relative error < 1e-15 | passed |
| P1 | M_k/P_k ∈ [0.8, 1.25] for k = 1, 2, 3 | 0.9999, 1.0002, 0.9998 | passed |
| P2 | rank agreement of M₁…M₆ with P₁…P₆ in at least 5 places | 6 of 6 | passed |

For k ≤ 9 every ratio lies within 1.2 % of 1. For k = 10 it is 0.961.

The sharp sum E₀/x^{1/2} gives fitted "amplitudes" between 0.8 and 13.5, about 10³–10⁴ times larger than the waves, and in a different order. This is the Montgomery sawtooth, and the Riesz-2 smoothing removes it.

**Reading.** The residue method that predicted the radical's γ/2 waves to within 3 % (KS-18 A2) transfers to φ unchanged. Here it agrees to within 0.02 % for the first three waves.

**Why the agreement is so tight.** The order-2 kernel 2/(s(s+1)(s+2)) makes the explicit formula converge absolutely, and the fit uses exact rational sums. The agreement is a check of the arithmetic of ζ(s − 1)/ζ(s), not a new phenomenon.

The range is finite. Nothing here is a theorem.

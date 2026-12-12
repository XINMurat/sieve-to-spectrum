# KS-27 results, 2026-12-12

Protocol: `../ks27-protocol-2026-12-12.md`, committed before the run.

| | Prediction | Result | Verdict |
|---|---|---|---|
| Gate | Hankel matrix exact; GOE ⟨r̃⟩ ∈ [0.52, 0.54]; Poisson ∈ [0.37, 0.40] | 0.527; 0.388 | passed |
| P1 | prime ⟨r̃⟩ within the range of 20 Cramér controls | **0.394**; controls 0.374–0.405 | passed |

**Descriptive.**
- Controls: mean 0.391, standard deviation 0.0074. The prime matrix scores z = 0.51.
- Largest eigenvalue: 487 for the prime matrix, 494 on average for the controls.
- Reference values for ⟨r̃⟩: Poisson 0.386, GOE 0.531, GUE 0.600.
- Both the prime matrix and the controls sit at **Poisson**, not GOE.

**Reading.** The Hankel operator of the additive fiber is not "chaotic". Its bulk spacings look like independent levels. The structure of the matrix sets this, not the primes: an ordinary Cramér model gives the same value. At this size and with this statistic, the arithmetic of the primes leaves no imprint on it. The operator built naively from the additive fiber therefore does not belong to the universality class of the zeros (GUE), and does not belong to GOE either. For the operator rung, the symmetry of a ↔ b does not by itself make a random-matrix operator.

This was checked for one size n and one statistic only.

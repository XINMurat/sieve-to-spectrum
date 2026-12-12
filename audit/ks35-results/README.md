# KS-35 results, 2026-12-13

The protocol, `../ks35-protocol-2026-12-13.md`, was committed before the run. The test covered 664 576 primes, 5 ≤ p ≤ 10⁷.

| | Prediction (base rate) | a = 2 | a = 3 | Verdict |
|---|---|---|---|---|
| Gate | log rule (500 cases); q₁₀₉₃(2) = q₃₅₁₁(2) = q₁₁(3) = 0 | exact | | passed |
| P1 | max \|z\| within the control band [0.96, 3.44] | 1.85 | 1.72 | held |
| P2 | corr(u₂, u₃) within [−0.0030, 0.0034] | 0.0023 | | held |
| P3 | KS test against U(0, 1), p > 0.01 | 0.95 | 0.58 | held |

**Descriptive.**
- The zeros in this range are only the known Wieferich-type primes: 1093 and 3511 for base 2, 11 and 1 006 003 for base 3.
- The final partial sums are S₂ = −34.1 and S₃ = +199.4. Both are inside the spread of the random walks.

**Reading.** The derivatives of a single number, taken across all primes, do not accumulate. They behave like an independent uniform random walk, and the columns for 2 and 3 are independent of each other. Within this range, Figure 9 shows no sign of a single derivative that serves all primes at once.

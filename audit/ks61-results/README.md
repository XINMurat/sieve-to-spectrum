# KS-61 results, 2026-12-13

The protocol `../ks61-protocol-2026-12-13.md` was committed before the run (506fe1e). One run of about 15 min. F_c(s) = Σ' (x² + c·y²)^{−s}, window 1 ≤ Im s ≤ 40, seventeen values of c, and three zeros of c = 5 followed in c.

| | Required | Result | |
|---|---|---|---|
| G1 | c = 5: 31 zeros, 25 on the line, 6 off | 31, 25, 6 | passed |
| G2 | Z_c real to 10⁻¹² for c = 1.5, 3.5, 6.75 | largest ratio 10⁻²⁴ | passed |
| G3 | integer counts | all seventeen to three decimals | passed |
| G4 | c = 1 and c = 2: nothing off the line | 0 and 0 | passed |
| P1 | c = 3, 4, 7: nothing off the line | 0, 0, 0 | held |
| P2 | c = 6 and c = 8: at least one pair off | 6 and 8 zeros off | held |
| P3 | off the line at 6.5 and 7.5, none at 7 | 4, 10, and 0 | held |
| P4 | nothing off the line at c = 1.5, 2.5, 3.5 | 6, 10, 6 zeros off | **refuted** |
| P5 | the three zeros join the line for some c strictly between 4 and 5 | two do (4.44–4.46, 4.96–4.98); the third at 4.00–4.02 | **refuted at the edge** |

| c | zeros | on the line | off the line |
|---|---|---|---|
| **1** | 20 | 20 | **0** |
| 1.5 | 24 | 18 | 6 |
| **2** | 25 | 25 | **0** |
| 2.5 | 27 | 17 | 10 |
| **3** | 28 | 28 | **0** |
| 3.5 | 29 | 23 | 6 |
| **4** | 29 | 29 | **0** |
| 4.5 | 31 | 19 | 12 |
| 5 | 31 | 25 | 6 |
| 5.5 | 32 | 22 | 10 |
| 6 | 33 | 27 | 6 |
| 6.5 | 33 | 29 | 4 |
| 6.75 | 33 | 27 | 6 |
| **7** | 33 | 33 | **0** |
| 7.25 | 34 | 24 | 10 |
| 7.5 | 34 | 24 | 10 |
| 8 | 34 | 26 | 8 |

The three zeros of c = 5, followed in c until they join the line:

| zero at c = 5 | joins going down | joins going up |
|---|---|---|
| 0.933 + 15.67i | between 4.00 and 4.02, at height 16.34 | between 6.30 and 6.35, at height 14.98 |
| 0.938 + 29.98i | between 4.44 and 4.46, at height 31.07 | between 5.10 and 5.15, at height 29.72 |
| 0.697 + 36.37i | between 4.96 and 4.98, at height 36.55 | between 5.40 and 5.45, at height 35.41 |

## Reading

- **In this window every zero is on the line at c = 1, 2, 3, 4 and 7, and at no other value tried.** The twelve other values, integers and non-integers alike, have between 4 and 12 zeros off the line.
- **The dividing line among the integers is the number of classes, not unique factorization.** ℤ[√−3], ℤ[√−4] and ℤ[√−7] do not factor uniquely, and their series keep every zero on the line; 5, 6 and 8 do not. This is what the protocol expected, and it corrects the sentence under G4.
- **The integers with one class are isolated in the grid.** P4 expected the zeros to stay on the line between the small integers, by the argument that a simple zero on the line cannot leave it alone. The argument is correct and the expectation was wrong: zeros leave in pairs between 1 and 2, between 2 and 3, between 3 and 4, and are all back at each integer.
- **c = 5 is not a special point for its own off-line zeros.** Each of the three pairs exists on an interval of c that contains 5 (about 4.00–6.3, 4.45–5.15, 4.97–5.45) and is on the line outside it. Having a table without one class does not mark the value; having one class does.

## Post-hoc (not preregistered)

- **How P5 failed.** The first zero joins the line between c = 4.00 and 4.02, so it is not strictly inside (4, 5). The squares of its distance from the line at c = 4.06, 4.04, 4.02 are 0.0336, 0.0230, 0.0116, close to linear in c, which extrapolates to a meeting at c ≈ 4.000 to 4.001. The run did not resolve this.
- **What it meets there.** At c = 4 the zero found by the continuation is at height 16.3426. Checked after the run: L(s, χ₋₄) has a zero at 16.3425, and the finite factor 1 − 2^{−s} + 2^{1−2s} has one at 16.3846. So at c = 4 there is a close pair on the line, 0.04 apart, one member from the L-function and one from the factor at 2, and the off-line pair of c > 4 is what that close pair becomes. One case, seen after the run.
- **Square-root approach.** All six continuations approach the line with the distance falling faster and faster in c, as a pair meeting at a double zero does.
- **The number off the line does not grow steadily with c.** 6, 10, 6, 12, 6, 10, 6, 4, 6, 10, 10, 8 over the twelve values.
- **Two close pairs on the line at c = 3** were found only by the refinement.

## Limits

- Heights up to 40. "No zero off the line" means in this window.
- Whether the quiet set at each of 1, 2, 3, 4, 7 is a point or a short interval is not resolved: the nearest neighbours tried are 0.25 away at 7 and 0.5 away at the others, and the one continuation that reaches an integer does so within 0.02.

## Added on 2026-12-13, after the results were committed

- **A zero with Re s > 1 on one of the stored paths.** Seen while drawing the figure for the paper, in `results.json`: the pair that is at 0.938 + 29.98i for c = 5 has Re s > 1 for 4.60 ≤ c ≤ 4.94, with the largest value 1.083 at c = 4.76. At that point |F_c| = 5·10⁻¹⁵ with the stored double-precision coordinates, against 0.2 at a distance of 0.05, by the same evaluator. Not preregistered, and not checked by a second method.

## Added on 2026-12-13 (later): prior art

The quiet values and the way zeros leave the line are in McPhedran (arXiv:1601.01724) and Bétermin–Šamaj–Travěnec (arXiv:2110.09368). See the note added to `../ks63-results/README.md`.

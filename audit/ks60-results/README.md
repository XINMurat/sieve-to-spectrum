# KS-60 results, 2026-12-13

The protocol `../ks60-protocol-2026-12-13.md` was committed before the run (11b7f40). One run of about 75 min. F(s) = Σ' (x² + 5y²)^{−s} = A + B, with A = ζ·L(χ₋₂₀) and B = L(χ₋₄)·L(χ₅). Window 1 ≤ Im s ≤ 200, in 20 slices.

| | Required | Result | |
|---|---|---|---|
| G1 | lattice sum = A + B to 10⁻⁴ at s = 3 and s = 2 + 3i | 5·10⁻¹² and 4·10⁻⁷ | passed |
| G2 | A and B: integer counts, nothing off the line | 253 of 253 and 251 of 251 on the line | passed |
| G3 | Z real to 10⁻¹⁵ at t = 5, 50, 150 | largest ratio 3·10⁻²⁵ | passed |
| P1 | at least one pair of zeros of F off the line below 200 | 70 zeros off the line, 35 pairs | held |
| P2 | each one located, \|F\| < 10⁻¹⁵, mirror image also a zero | 35 located in Re s > ½, \|F\| < 10⁻²⁵, mirrors < 10⁻²¹ | held (see the note on the code) |
| P3 | at least 80% of the zeros on the line | 183 of 253 = 72.3% | **refuted** |
| P4 | no off-line zero with Re s > 1 | largest real part 0.955 | held |

| | zeros in the window | on the line | off the line |
|---|---|---|---|
| F = A + B | 253 | 183 | 70 |
| A (Dedekind zeta) | 253 | 253 | 0 |
| B (class character) | 251 | 251 | 0 |

- The first off-line zero is at 0.93297 + 15.66825i, with its mirror at 0.06703 + 15.66825i.
- Every slice but two (1–10 and 170–180) has zeros off the line.
- The real parts of the 35 zeros right of the line run from 0.556 to 0.955.
- One cut was moved, from 170 to 170.137, as the protocol allows. Two zeros on the line were found by the refinement for close pairs.

## Note on the code (the verdict printed for P2)

- The run printed `P2: False`, and `results.json` holds that value. The test in the script was wrong: it compared the number of off-line zeros (70, both sides of the line) with the length of the list of located roots (37), and that list holds only roots with Re s > ½ and counts two of them twice, because neighbouring slices overlap by 0.5 in the search.
- By the protocol's wording P2 holds: 35 distinct roots right of the line, each with its mirror, make 70, and in every slice twice the number of roots located equals the off-line count.
- The evaluation was corrected in a separate commit, which recomputes the verdict from the stored results without rerunning. The original value is kept in the file.

## Reading

- **Each half keeps its zeros on the line; the sum does not.** A and B each have an Euler product, and all 504 of their zeros in the window are on the line. Their sum has the same functional equation, no Euler product, and 28% of its zeros off the line.
- **This is the known result, reproduced.** Potter and Titchmarsh are credited with one off-line zero for this form, Davenport and Heilbronn with the general statement. The position of the first zero was not known to me before the run and was not checked against the literature after it.
- **What it says about seed G4.** F is the counting series of the elements of ℤ[√−5], the ring where irreducible and prime differ. Counting by ideals gives A, which stays on the line. Counting by elements gives F, which does not. For G3 this narrows what the shadows need: a functional equation and the right density are not enough, and the Euler product is what was removed.

## Post-hoc (not preregistered)

- **P3 failed, and the estimate behind it was a guess.** I expected the off-line zeros to be rare at this height. They are more than a quarter of the zeros from the second slice on, with no trend towards fewer: 2 of 8 in 10–20, 8 of 16 in 150–160.
- **No off-line zero lies close to the line.** The smallest distance is 0.056. This was not predicted and is one window.
- **A and F have the same number of zeros in the window (253).** B has 251.
- **The run took five times the estimate.** Nineteen slices needed the grid search, where I had planned for a few.

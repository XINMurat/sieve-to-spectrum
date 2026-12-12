# KS-54 results, 2026-12-13

The protocol `../ks54-protocol-2026-12-13.md` was committed before the run. It took one run of 11.5 min. The median |det| on the scan is 1.187.

| | Required | Result | |
|---|---|---|---|
| G | M = 32 against M = 40 within 1% | 0.09608 against 0.09597, 0.1% | passed |
| C1 | deepest minimum within 0.02 of 9.5337, below 1% of the median | t = 9.53, 0.88% of the median | held |
| C2 | at 7.0673 and 10.5110: ≥ 20% of the median, and no local minimum within 0.05 | 36% and 71%; **but a shallow minimum at t = 7.05** (36% of the median) | refuted as written |

## Reading

- **C1 identifies KS-53's dip at 9.56 with the first cusp form.** On Re s = ½ the determinant falls to under 1% of its typical size at t = 9.53, within the grid step of r₁ = 9.5337.
- **C2 failed on its second clause only.**
  - The Riemann position 7.0673 still shows a shallow dip on Re s = ½ (36% of the median, against 0.9% for the cusp form). Near 10.51 there is a dip at 10.45, just outside the 0.05 window, at 70%.
  - These are the mirror image of KS-53's shallow dip at 9.56: each zero leaves a shadow on the line ¼ away.
  - The preregistered "no local minimum" clause did not allow for that shadow, so the result is recorded as refuted.
- **The depth contrast does hold.**

  | | depth on Re s = ¼ | depth on Re s = ½ |
  |---|---|---|
  | Riemann zero (γ₁/2) | 0.016 | 0.42 |
  | cusp form | 1.13 | 0.010 |

  Each kind of zero is deep on its own line and shallow on the other.
- **What is now measured, not interpreted:** the operator built from the table with j ↦ 1/j has two kinds of zero on two different lines. The Riemann zeros are at Re s = ¼, that is ρ/2, the scattering part. The cusp form is at Re s = ½, the self-adjoint, positive part.

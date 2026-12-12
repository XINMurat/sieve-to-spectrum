# KS-53 results (demonstration), 2026-12-13

The protocol `../ks53-protocol-2026-12-13.md` was committed before the code and the run. It took one run of 7.4 min.

| | Required | Result | |
|---|---|---|---|
| G1 | leading eigenvalue of L₁ = 1 | 1.000000000000004 | passed |
| G2 | M = 32 against M = 40 at s = ¼ + 7i | 0.14389 against 0.14380, 0.06% | passed |
| D1 | Wirsing −0.3036630029 | −0.3036630029 (error 3·10⁻¹²) | held |
| D2 | two deepest minima within 0.05 of 7.0673 and 10.5110 | 7.06 and 10.52 (\|det\| 0.016 and 0.059) | held |

## Post-hoc (not preregistered)

- The scan also has a third, shallow minimum at t = 9.56, with |det| = 1.13.
- The first Maass cusp form of PSL₂(ℤ) has r₁ ≈ 9.5337 (from memory), and its zero of Z sits at s = ½ + 9.5337i.
- So t = 9.56 on the line Re s = ¼ is plausibly that zero, seen from a distance of ¼. This is not tested.

## Reading

- The operator is built only from x ↦ 1/(x + n), that is the table with j replaced by 1/j, iterated as continued fractions.
- It reproduces Wirsing's constant. Its Fredholm determinant vanishes on the line Re s = ¼ exactly at γ/2 for the first two Riemann zeros.
- The zeros appear as zeros of the determinant at s = ρ/2: scattering resonances of the modular surface, not eigenvalues of a self-adjoint operator. This is the known picture (Mayer; Lewis–Zagier). No new mathematics.

# KS-65 results, 2026-12-13

Protocol: `../ks65-protocol-2026-12-13.md` (committed before the run, bb8b1e8). Code: `code/tohum65_bant.py`. One run.

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | λ_min at log 14, band 60 equals KS-57's 3.5894885·10⁻⁴⁷ | 3.589488507·10⁻⁴⁷ | passed |
| G2 | band 150: same at 220 digits and with twice the quadrature | identical to the ten digits printed | passed |
| G3 | λ_min does not increase with the band | true at both windows | passed |

## Measurements

| window | band | dimension | λ_min | log₁₀ | eigenvalues above 0.5 | the rest |
|---|---|---|---|---|---|---|
| log 14 | 60 | 27 | 3.59·10⁻⁴⁷ | −46.44 | 14 | 13 |
| log 14 | 90 | 39 | 5.08·10⁻⁵⁶ | −55.29 | 26 | 13 |
| log 14 | 120 | 52 | 2.06·10⁻⁶¹ | −60.69 | 38 | 14 |
| log 14 | 150 | 65 | 4.54·10⁻⁶⁴ | −63.34 | 51 | 14 |
| log 6 | 60 | 19 | 2.04·10⁻²² | −21.69 | 14 | 5 |
| log 6 | 90 | 27 | 1.22·10⁻²² | −21.91 | 22 | 5 |
| log 6 | 120 | 36 | 9.52·10⁻²³ | −22.02 | 31 | 5 |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | log₁₀ λ_min at log 14, band 150 in [−65.5, −62.5] | −63.34 | held |
| P2 | change below 1 decade between bands 120 and 150 | 2.66 decades | **refuted** |
| P3 | log 6, band 120: within a factor 3 of 2.04·10⁻²² and of 1.09·10⁻²² | factors 0.47 and 0.87 | held |
| P4 | large eigenvalues within 1 of 26, 39, 53 at bands 90, 120, 150 | 26, 38, 51 | **refuted** (off by 2 at 150) |

## Reading

- **The band was the limit at log 14.** Widening it from 60 to 150 lowers λ_min by 17 decades, and the value at 150 falls where the interpolation in Zhu's Table 3 put it (−63.5).
- **But the value has not converged.** The steps are 8.9, 5.4 and 2.7 decades and the last is not small. By the protocol's own rule, with P2 refuted no number-by-number comparison can be made at this window. That P1 held is therefore partly a matter of where the band stopped. A lower value at a wider band would not contradict his table, whose entries are upper bounds, but this run does not show where the value settles.
- **At log 6 the value had nearly converged at band 60:** it moves by a factor 2.1 from 60 to 120, and at 120 it is 9.5·10⁻²³ against the 1.09·10⁻²² interpolated from his bounds (his text puts the even floor 20 to 40% below those bounds).
- **The rule "zeros in the band plus one" for the large eigenvalues is refuted.** It fails by 2 at log 14, band 150, and at log 6 it was never tested here beyond band 60: the counts there are 14, 22, 31 against 14, 26, 39 from the rule.

## Post-hoc observations (not predicted in this form)

- **The number of eigenvalues that are not large barely moves with the band:** 13, 13, 14, 14 at log 14 and 5, 5, 5 at log 6. The protocol had noted that the rule implied this at log 14 (13, 13, 13, 12); the statement that it is the *small* count that is fixed by the window, and the large count that follows the dimension, was formed after seeing the log 6 rows.
- The count is not N(T*) of Zhu's table (24 and 6 at these windows) in either case. No reading is offered.
- If the steps at log 14 keep roughly halving, the limit would be near −66. This is an extrapolation from three differences.

## What this does not show

- One window compared with one interpolated value from a table of upper bounds; normalisations not matched term by term.
- Nothing about positivity or its reason.

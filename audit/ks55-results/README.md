# KS-55 results, 2026-12-13

The protocol `../ks55-protocol-2026-12-13.md` and the code were committed before the run (c06fe89). It took one run of 78 s. λ_min is the minimum of the Weil form over unit-norm test functions in the span, for a window of length L.

| | Required | Result | |
|---|---|---|---|
| G | prime side = zero side within 10⁻⁴ at every L | 2.2·10⁻⁵ … 5.1·10⁻⁵ | passed |
| A1 | true primes: λ_min ≥ −10⁻⁶ at every L | smallest value −1.7·10⁻¹² | held |
| A2 | L = 0.6: λ_min > 10⁻⁶ | 0.0097 | held |
| B | 20 Cramér seeds: λ_min < −1 at every L ≥ 8 | −5.6 at worst; medians −7.4, −10.0, −12.1, −14.3 | held |
| C1 | delete 2, L = log 10⁶: [−0.58, −0.45] | −0.5735 (derived −0.574) | held |
| C2 | delete 101: [−0.75, −0.45] | −0.6270 (derived about −0.63) | held |
| C3 | delete 10007: [−0.10, −0.04], and negative at L = 12 | −0.0921 at both (derived about −0.092) | held |
| D1 | δ = 0.1: negative at every L ≥ 4 | −0.096 … −4.77 | held |
| D2 | log₁₀ of λ_min(0.01)/λ_min(0.001) in [1.8, 2.2] | 2.009 | held |
| D3 | slope in L for δ = 0.01 in [2.5, 4.0] | 3.05 | held |

Sanity: for L < log p the deleted-prime arm equals the true arm to the last digit.

## Reading

- **The instrument works as derived.** The prime-side matrix reproduces the zero-side matrix, and the three sizes written in advance from pencil derivations came out within a few per cent.
- **True primes: not negative.** This arm is forced by the verified zeros. It is not evidence for RH.
- **One prime is enough to lose positivity.** Deleting 10007, one prime among the 78 498 below 10⁶, turns the form negative by 0.092, against a tolerance of 10⁻⁶. The effect starts at the first window longer than log p and its size depends on p and the window alone.
- **Cramér primes are far outside.** No seed is closer to zero than −5.6 at L ≥ 8. The earlier coarse statistics (KS-27, 29, 30, 31, 33) could not separate them; the sign of this form does. That is a theorem at work, not a discovery.
- **An off-line zero is seen at a displacement of 0.001.** At L = log 10⁶ a quartet at ½ ± 0.001 gives −4.2·10⁻⁴, four hundred times the tolerance.

## Post-hoc (not preregistered)

- **The constant of the δ²L³ law is 1/6.** λ_min/(−δ²L³/6) for δ = 0.01 is 0.81, 0.92, 0.95, 0.98, 0.98, 0.98 for L = 4 … log 10⁶. The derivation gave 1/6 as the unwindowed bound and expected a smaller constant; the basis reaches the bound.
- **Extrapolating that law**, the tolerance 10⁻⁶ would be crossed at δ ≈ 5·10⁻⁵ at this L. Not run.
- **The form has about 20 eigenvalues above 10⁻⁶ at every L ≥ 4**, while its dimension grows from 53 to 177. A fixed number of directions carries the form; the rest is numerically null. This is the same fixed layer KS-43 measured, seen through another instrument. The count was not predicted.
- **Deleting 101** is already negative at L = 6 (−0.459 = half of 2 log p/√p, two blocks), and deleting 10007 at L = 10.

## What it does not show

- Nothing about where positivity comes from. The form is positive for any system whose zeros are real (seed W4). The run measures that the true primes have this property within the window and that small departures lose it; it does not exhibit a surface, an H¹ or any second dimension.
- Nothing new mathematically: Weil's criterion, Yoshida 1992, Bombieri 2000, Connes–Consani 2021, Connes–Consani–Moscovici 2025. The control arms were not searched in the literature.

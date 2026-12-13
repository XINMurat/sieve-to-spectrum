# KS-59 results, 2026-12-13

The protocol `../ks59-protocol-2026-12-13.md` and the code were committed before the run (28c8e1a). One run of 18 min. F_a(τ) = Re ξ(½ + a + iτ); the statistic is the median distance from γ to the nearest zero of F_a, in units of the enclosing gap. Unrelated points give 0.25.

| | Required | Result | |
|---|---|---|---|
| G | a = 0.5 on B1 gives 0.0589 ± 0.002 from 28 zeros | 0.0589, 28 zeros | passed |
| H1 | on B1 the median rises with a; at a = 0.125 it is ≤ 0.025 | 0.0039, 0.0157, 0.0589, 0.194 | held |
| H2 | at a = 0.5, B2 and B3 above B1 | 0.127 and 0.157 against 0.059 | held |
| H3 | B2 in [0.10, 0.25]; B3 in [0.15, 0.30] | 0.127; 0.157 | held |

| Band | zeros | mean gap g | a/g at a = 0.5 | median |
|---|---|---|---|---|
| B1 | 1–29 | 3.02 | 0.17 | 0.059 |
| B2 | 1001–1100 | 1.16 | 0.43 | 0.127 |
| B3 | 10001–10100 | 0.86 | 0.58 | 0.157 |

## Reading

- **The shadow is the shifted average.** The distance is set by the shift a and goes to zero with it: at a = 0.125 the zeros of F_a sit within 0.4% of a gap from the zeros of ζ. KS-58's y = 1 is the case a = ½.
- **It fades with height.** At a fixed shift of ½ the median rises from 0.059 near the first zeros to 0.157 near the 10 000th, as the gaps shrink towards the shift. It has not reached 0.25 there.
- So KS-58's surprise has an ordinary cause. At y = 1 the cut-off reads ξ one half to the right of the critical line. It does not carry the zeros of ζ onto the line; it places its own zeros near them, less and less closely as t grows.

## Post-hoc (not preregistered)

- **The dependence on a is quadratic, not proportional.** Each halving of a divides the median by about 4 (0.194, 0.059, 0.0157, 0.0039: ratios 3.3, 3.8, 4.0). The estimate in the protocol assumed proportionality and gave 0.015 for a = 0.125; the result is 0.004. H1 held because its bound was loose, and the argument written under it was wrong in this detail.
- **Why quadratic.** F_a is even in a, so F_a = ξ − (a²/2)·ξ″ + …, taken along the critical line. A zero then moves by about (a²/2)·ξ″/ξ′. The phase argument of the protocol missed this.
- **The height dependence is slower than a² in a/g.** A quadratic law from B1 would give 0.40 on B2, above the ceiling; the result is 0.127. The small-shift expansion no longer applies when a/g is about ½.
- **Mean gap of B1.** The protocol wrote 3.4; the value is 3.02.

## What it does not show

- The run assumes RH in the bands used, which is known numerically there.
- The attribution of shifted averages to Pólya and de Bruijn is still from memory.
- Nothing here bears on whether another closure of the cusp could give the zeros of ζ.
